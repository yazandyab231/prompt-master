"""Tests for assistant.py. Run:  python3 -m unittest discover -s tests -v

No network is needed: a fake Binance (tests/fake_binance.py) checks
signatures the way the real one does, and market maths uses real responses
saved in tests/fixtures/.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import pty
import select
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
import warnings
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

import assistant as A  # noqa: E402
from fake_binance import FakeBinance  # noqa: E402

FIX = HERE / "fixtures"
SCRIPT = str(ROOT / "assistant.py")


def clean_env(**extra):
    env = {k: v for k, v in os.environ.items()
           if not (k in A.AGENT_ENV_MARKERS or k.startswith("CLAUDE_CODE_"))}
    env.update(extra)
    return env


def run_pty(args, env, answers, timeout=30):
    """Run assistant.py on a real pseudo-terminal, typing each answer when its
    prompt appears, like a person at a keyboard. Returns (exit code, output)."""
    with warnings.catch_warnings():
        # the child only calls execve, so the multi-threaded fork warning does not apply
        warnings.simplefilter("ignore", DeprecationWarning)
        pid, fd = pty.fork()
    if pid == 0:  # child
        os.execve(sys.executable, [sys.executable, SCRIPT] + args, env)
    out = b""
    pending = list(answers)
    deadline = time.time() + timeout
    while time.time() < deadline:
        r, _, _ = select.select([fd], [], [], 0.2)
        if r:
            try:
                chunk = os.read(fd, 4096)
            except OSError:
                break
            if not chunk:
                break
            out += chunk
        if pending and pending[0][0].encode() in out.split(b"\n")[-1] + b"":
            os.write(fd, (pending.pop(0)[1] + "\n").encode())
            out += b"\n"
    _, status = os.waitpid(pid, 0)
    return os.waitstatus_to_exitcode(status), out.decode("utf-8", "replace").replace("\r", "")


class Pure(unittest.TestCase):
    def test_signature_matches_binance_docs_example(self):
        # Example from Binance's REST API docs, "SIGNED request example (HMAC)".
        q = ("symbol=LTCBTC&side=BUY&type=LIMIT&timeInForce=GTC&quantity=1&price=0.1"
             "&recvWindow=5000&timestamp=1499827319559")
        secret = "NhqPtmdSJYdKjVHjA7PZj4Mge3R5YNiP1e3UZjInClVN65XAbvqqM6A7H5fATj0j"
        self.assertEqual(A.sign(q, secret), "c8db56825ae71d6d79447849e617115f4a920fa2acdcab2b053c4b2838bd6b71")

    def test_floor_to_step(self):
        self.assertEqual(A.floor_to_step(Decimal("0.0039960"), Decimal("0.00001")), Decimal("0.00399"))
        self.assertEqual(A.floor_to_step(Decimal("1.6649"), Decimal("0.001")), Decimal("1.664"))
        self.assertEqual(A.fmt_qty(Decimal("0.00399000")), "0.00399")

    def test_market_stats_against_independent_maths(self):
        t24 = json.loads((FIX / "btc_24hr.json").read_text())
        daily = json.loads((FIX / "btc_daily.json").read_text())
        week = json.loads((FIX / "btc_week.json").read_text())
        now = int((FIX / "now_ms.txt").read_text())
        s = A.compute_coin_stats("BTC", "USDT", t24, daily, week, now)
        closed = [float(k[4]) for k in daily if int(k[6]) < now]
        self.assertEqual(len(closed), 230)             # today's unfinished day is left out
        self.assertAlmostEqual(s["sma50"], sum(closed[-50:]) / 50, places=6)
        self.assertAlmostEqual(s["sma200"], sum(closed[-200:]) / 200, places=6)
        price = float(t24["lastPrice"])
        self.assertAlmostEqual(s["change_7d_pct"], (price - float(week[0][1])) / float(week[0][1]) * 100, places=6)
        self.assertEqual(s["change_24h_pct"], float(t24["priceChangePercent"]))
        # week kline opened ~7 days before 'now'
        self.assertLess(abs(now - 7 * 86400000 - int(week[0][0])), 3600 * 1000 + 1)

    def test_trend_wording(self):
        def stats(price, closes):
            daily = [[0, "0", "0", "0", str(c), "0", 0, "1000"] for c in closes]
            t24 = {"lastPrice": str(price), "priceChangePercent": "0", "highPrice": "0", "lowPrice": "0",
                   "quoteVolume": "1000"}
            return A.compute_coin_stats("BTC", "USDT", t24, daily, [], 10)
        self.assertIn("up:", stats(200, [100] * 200)["trend"])
        self.assertIn("down:", stats(50, [100] * 200)["trend"])
        self.assertIn("unsure", stats(50, [100] * 20)["trend"])
        s = stats(50, [100] * 20)
        self.assertIsNone(s["change_7d_pct"])
        self.assertTrue(s["notes"])

    def test_cost_basis_average_cost(self):
        trades = [
            {"id": 1, "time": 1, "isBuyer": True, "qty": "1", "price": "100", "quoteQty": "100",
             "commission": "0.001", "commissionAsset": "SOL"},
            {"id": 2, "time": 2, "isBuyer": True, "qty": "1", "price": "200", "quoteQty": "200",
             "commission": "0.2", "commissionAsset": "USDT"},
            {"id": 3, "time": 3, "isBuyer": False, "qty": "0.5", "price": "300", "quoteQty": "150",
             "commission": "0.15", "commissionAsset": "USDT"},
            {"id": 4, "time": 4, "isBuyer": True, "qty": "1", "price": "10", "quoteQty": "10",
             "commission": "0.01", "commissionAsset": "BNB"},
        ]
        b = A.cost_basis(trades[:3], "SOL", "USDT")
        held = Decimal("1.999")
        avg = Decimal("300.2") / held
        self.assertEqual(b["qty"], held - Decimal("0.5"))
        self.assertAlmostEqual(float(b["avg"]), float(avg), places=9)
        self.assertAlmostEqual(float(b["realized"]), float(Decimal("149.85") - avg * Decimal("0.5")), places=9)
        b2 = A.cost_basis(trades, "SOL", "USDT")
        self.assertEqual(b2["other_fees"], {"BNB": Decimal("0.01")})

    def test_holding_with_unknown_cost(self):
        b = A.cost_basis([{"id": 1, "time": 1, "isBuyer": True, "qty": "1", "price": "100", "quoteQty": "100",
                           "commission": "0", "commissionAsset": "USDT"}], "SOL", "USDT")
        r = A.holding_pnl(Decimal("3"), Decimal("110"), b)
        self.assertEqual(r["unknown_cost_qty"], Decimal("2"))
        self.assertEqual(r["unrealized"], Decimal("10"))
        r0 = A.holding_pnl(Decimal("2"), Decimal("110"), A.cost_basis([], "SOL", "USDT"))
        self.assertIsNone(r0["unrealized"])
        self.assertEqual(r0["unknown_cost_qty"], Decimal("2"))

    def test_resolve_stop_limits(self):
        cfg = dict(A.DEFAULT_CONFIG)
        f = {"PRICE_FILTER": {"tickSize": "0.01"}}
        self.assertEqual(A.resolve_stop(None, 8, Decimal("60"), f, cfg), Decimal("55.20"))
        with self.assertRaises(A.AssistantError):
            A.resolve_stop("61", None, Decimal("60"), f, cfg)       # above the price
        with self.assertRaises(A.AssistantError):
            A.resolve_stop("59.9", None, Decimal("60"), f, cfg)     # too close (0.2%)
        with self.assertRaises(A.AssistantError):
            A.resolve_stop("40", None, Decimal("60"), f, cfg)       # too far (33%)

    def test_stop_uses_market_stop_when_supported(self):
        info = {"orderTypes": ["STOP_LOSS", "STOP_LOSS_LIMIT"]}
        p = A.stop_order_params("SOLUSDT", Decimal("1.5"), Decimal("55.2"), info, {}, "x")
        self.assertEqual(p["type"], "STOP_LOSS")
        info = {"orderTypes": ["STOP_LOSS_LIMIT"]}
        p = A.stop_order_params("SOLUSDT", Decimal("1.5"), Decimal("55.2"), info,
                                {"PRICE_FILTER": {"tickSize": "0.01"}}, "x")
        self.assertEqual((p["type"], p["price"], p["timeInForce"]), ("STOP_LOSS_LIMIT", "54.09", "GTC"))


class EndToEnd(unittest.TestCase):
    """Real HTTP + signing against the fake exchange, real terminal for approvals."""

    def setUp(self):
        self.home = tempfile.mkdtemp()
        self.fake = FakeBinance(balances={"USDT": "1000"})
        self.env = clean_env(CRYPTO_ASSISTANT_HOME=self.home, CRYPTO_ASSISTANT_TESTNET_URL=self.fake.url,
                             CRYPTO_ASSISTANT_LIVE_URL=self.fake.url, CRYPTO_ASSISTANT_MARKET_URLS=self.fake.url)
        self.agent_env = dict(self.env, CLAUDECODE="1")

    def tearDown(self):
        self.fake.stop()
        shutil.rmtree(self.home, ignore_errors=True)

    def cli(self, *args, env=None):
        r = subprocess.run([sys.executable, SCRIPT, *args], env=env or self.agent_env,
                           capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=60)
        return r.returncode, r.stdout + r.stderr

    def setup_keys(self):
        code, out = run_pty(["setup-keys", "testnet"], self.env,
                            [("API Key", self.fake.api_key), ("Secret Key", self.fake.secret)])
        self.assertEqual(code, 0, out)
        self.assertNotIn(self.fake.secret, out)         # never echoed
        return out

    def approve(self, *answers):
        return run_pty(["approve"], self.env, [("Type YES", a) for a in answers])

    def proposals(self):
        return list(Path(self.home, "proposals").glob("*.json"))

    # -- the human-only gate --
    def test_agent_cannot_run_human_only_commands(self):
        for cmd in (["approve"], ["setup-keys", "testnet"], ["go-live"]):
            code, out = self.cli(*cmd)
            self.assertEqual(code, 2, out)
            self.assertIn("OWN terminal", out)

    def test_no_keyboard_cannot_approve_even_outside_claude(self):
        code, out = self.cli("approve", env=self.env)       # no CLAUDECODE, but stdin is not a terminal
        self.assertEqual(code, 2, out)
        self.assertIn("real keyboard", out)

    def test_setup_keys_rejects_a_wrong_key(self):
        code, out = run_pty(["setup-keys", "testnet"], self.env, [("API Key", "x" * 64), ("Secret Key", "y" * 64)])
        self.assertNotEqual(code, 0)
        self.assertIn("did not accept", out)
        self.assertFalse(Path(self.home, "keys-testnet.json").exists())

    def test_saved_key_file_is_private(self):
        self.setup_keys()
        mode = Path(self.home, "keys-testnet.json").stat().st_mode & 0o777
        self.assertEqual(mode, 0o600)

    # -- proposals --
    def test_proposal_rules(self):
        self.assertEqual(self.cli("propose", "buy", "SOL", "100", "--stop-pct", "8")[0], 2)  # no reason
        code, out = self.cli("propose", "buy", "SOL", "5000", "--stop-pct", "8", "--reason", "r")
        self.assertIn("above the testnet limit", out)
        code, out = self.cli("propose", "buy", "SOL", "100", "--reason", "r")
        self.assertIn("exactly one of --stop", out)
        code, out = self.cli("propose", "buy", "SOL", "100", "--stop-pct", "40", "--reason", "r")
        self.assertIn("between", out)
        code, out = self.cli("propose", "buy", "DOGE", "100", "--stop-pct", "8", "--reason", "r")
        self.assertIn("Only BTC, ETH, SOL", out)
        self.assertEqual(self.proposals(), [])
        code, out = self.cli("propose", "buy", "SOL", "100", "--stop-pct", "8", "--reason", "test")
        self.assertEqual(code, 0, out)
        self.assertIn("NOTHING HAS BEEN ORDERED", out)
        self.assertEqual(self.fake.orders_seen, [])

    # -- full flows --
    def test_buy_with_stop_then_sell_all(self):
        self.setup_keys()
        self.cli("propose", "buy", "SOL", "100", "--stop-pct", "8", "--reason", "testing a buy")
        code, out = self.approve("YES")
        self.assertEqual(code, 0, out)
        self.assertIn("PRACTICE MONEY", out)
        self.assertIn("BOUGHT", out)
        self.assertIn("STOP-LOSS placed", out)
        buy, stop = self.fake.orders_seen
        self.assertEqual((buy["type"], buy["quoteOrderQty"]), ("MARKET", "100"))
        # fake fills 1.66667 SOL, 0.1% fee in SOL -> 1.66500333 net -> floored to the 0.001 step
        self.assertEqual((stop["type"], stop["quantity"], stop["stopPrice"]), ("STOP_LOSS", "1.665", "55.2"))
        self.assertEqual(self.proposals(), [])

        code, out = self.cli("report")
        self.assertIn("SOL: 1.66500333", out)
        self.assertIn("avg cost", out)
        self.assertIn("open order", out)
        self.assertIn("PRACTICE: day 0", out)

        self.cli("propose", "sell", "SOL", "all", "--reason", "testing a sell")
        code, out = self.approve("YES")
        self.assertIn("Cancelled stop-loss", out)
        self.assertIn("SOLD 1.665", out)
        self.assertEqual(self.fake.open, {})
        code, out = self.cli("journal")
        self.assertIn("Realized practice profit/loss", out)

    def test_partial_sell_keeps_the_rest_protected(self):
        self.setup_keys()
        self.cli("propose", "buy", "SOL", "100", "--stop", "55", "--reason", "r")
        self.approve("YES")
        self.cli("propose", "sell", "SOL", "1", "--reason", "take some profit")
        code, out = self.approve("YES")
        self.assertIn("New stop-loss for the remaining 0.665 SOL at 55", out)
        (o,) = self.fake.open.values()
        self.assertEqual((o["origQty"], o["stopPrice"]), ("0.665", "55"))

    def test_cancel_a_stop_loss(self):
        self.setup_keys()
        self.assertIn("Cancel needs one of", self.cli("propose", "cancel", "DOGEUSDT", "1", "--reason", "r")[1])
        self.cli("propose", "buy", "SOL", "100", "--stop-pct", "8", "--reason", "r")
        self.approve("YES")
        (oid,) = self.fake.open
        self.cli("propose", "cancel", "SOLUSDT", str(oid), "--reason", "r")
        code, out = self.approve("YES")
        self.assertIn("NO stop-loss", out)        # warned before YES
        self.assertIn(f"Cancelled order #{oid}", out)
        self.assertEqual(self.fake.open, {})

    def test_failed_stop_is_shouted_and_journaled(self):
        self.setup_keys()
        self.fake.fail_stop = 2
        self.cli("propose", "buy", "SOL", "100", "--stop-pct", "8", "--reason", "r")
        code, out = self.approve("YES")
        self.assertIn("UNPROTECTED", out)
        journal = [json.loads(line) for line in Path(self.home, "journal.jsonl").read_text().splitlines()]
        self.assertTrue(journal[-1]["stop_failed"])
        code, out = self.cli("report")
        self.assertIn("has a stop-loss", out)        # report warns: bought coins without a stop

    def test_no_deletes_and_enter_skips(self):
        self.setup_keys()
        self.cli("propose", "buy", "SOL", "100", "--stop-pct", "8", "--reason", "r")
        code, out = self.approve("")
        self.assertIn("Skipped for now", out)
        self.assertEqual(len(self.proposals()), 1)
        code, out = self.approve("NO")
        self.assertIn("Deleted. Nothing was ordered.", out)
        self.assertEqual(self.proposals(), [])
        self.assertEqual(self.fake.orders_seen, [])

    def test_anything_but_exact_YES_orders_nothing(self):
        self.setup_keys()
        self.cli("propose", "buy", "SOL", "100", "--stop-pct", "8", "--reason", "r")
        for answer in ("yes", "y", "YES please", "ok"):
            self.approve(answer)
        self.assertEqual(self.fake.orders_seen, [])

    def test_expired_proposal_is_not_placed(self):
        self.setup_keys()
        self.cli("propose", "buy", "SOL", "100", "--stop-pct", "8", "--reason", "r")
        (path,) = self.proposals()
        p = json.loads(path.read_text())
        p["expires_at"] = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(minutes=1)).isoformat()
        path.write_text(json.dumps(p))
        code, out = self.approve("YES")
        self.assertIn("EXPIRED", out)
        self.assertEqual(self.fake.orders_seen, [])

    def test_insufficient_funds_is_explained_not_sent(self):
        self.setup_keys()
        self.fake.balances["USDT"] = Decimal("50")
        self.cli("propose", "buy", "SOL", "100", "--stop-pct", "8", "--reason", "r")
        code, out = self.approve("YES")
        self.assertIn("Not enough USDT", out)
        self.assertEqual(self.fake.orders_seen, [])

    def test_live_mode_refuses_unsafe_key(self):
        self.setup_keys()
        Path(self.home, "keys-live.json").write_text(Path(self.home, "keys-testnet.json").read_text())
        Path(self.home, "config.json").write_text(json.dumps({"mode": "live"}))
        self.cli("propose", "buy", "SOL", "50", "--stop-pct", "8", "--reason", "r")
        self.fake.restrictions = {"ipRestrict": False, "enableWithdrawals": True}
        code, out = self.approve("YES")
        self.assertIn("withdrawals are ON", out)
        self.assertIn("NOT restricted", out)
        self.assertEqual(self.fake.orders_seen, [])
        self.fake.restrictions = {"ipRestrict": True, "enableWithdrawals": False}
        code, out = self.approve("YES")
        self.assertIn("REAL MONEY", out)
        self.assertEqual(len(self.fake.orders_seen), 2)

    def test_go_live_needs_practice_days(self):
        self.setup_keys()
        code, out = run_pty(["go-live"], self.env, [])
        self.assertIn("Not switching", out)
        self.assertEqual(json.loads(Path(self.home, "config.json").read_text())["mode"]
                         if Path(self.home, "config.json").exists() else "testnet", "testnet")

    def test_journal_survives_testnet_reset(self):
        self.setup_keys()
        self.cli("propose", "buy", "SOL", "100", "--stop-pct", "8", "--reason", "r")
        self.approve("YES")
        # the monthly testnet wipe: exchange forgets everything
        self.fake.trades.clear()
        self.fake.open.clear()
        self.fake.balances = {"USDT": Decimal("1000")}
        self.fake.locked = {}
        code, out = self.cli("journal")
        self.assertIn("still holding 1.66500333", out)


if __name__ == "__main__":
    unittest.main()
