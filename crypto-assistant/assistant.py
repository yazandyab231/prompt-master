#!/usr/bin/env python3
"""Crypto assistant for BTC, ETH and SOL on Binance Spot.

Claude may read market data, write the morning report and PROPOSE orders.
Only a person typing at a real terminal can APPROVE an order
(`python3 assistant.py approve`). Claude cannot do that step: the approve,
setup-keys and go-live commands refuse to run inside Claude Code, refuse
to run without a real keyboard, and the folder's .claude/settings.json
denies them to Claude as well.

Only Python's standard library is used, so nothing extra has to be installed.
Data lives in ~/.crypto-assistant (or CRYPTO_ASSISTANT_HOME).
"""
from __future__ import annotations

import argparse
import datetime as dt
import getpass
import hashlib
import hmac
import json
import os
import secrets
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from decimal import ROUND_DOWN, Decimal
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

VERSION = "1.0.0"

# --------------------------------------------------------------------------
# Places and defaults
# --------------------------------------------------------------------------

LIVE_URL = os.environ.get("CRYPTO_ASSISTANT_LIVE_URL", "https://api.binance.com")
TESTNET_URL = os.environ.get("CRYPTO_ASSISTANT_TESTNET_URL", "https://testnet.binance.vision")
# Public market data of the REAL market. No key needed, used in both modes so
# the report and trend always describe the real market, not the testnet.
MARKET_DATA_URLS = [
    u for u in os.environ.get(
        "CRYPTO_ASSISTANT_MARKET_URLS",
        "https://data-api.binance.vision,https://api.binance.com",
    ).split(",") if u
]

ALLOWED_COINS = ("BTC", "ETH", "SOL")

DEFAULT_CONFIG: Dict[str, Any] = {
    "mode": "testnet",              # "testnet" (practice money) or "live" (real money)
    "quote": "USDT",                # the coin you pay with. EU users may need USDC.
    "coins": ["BTC", "ETH", "SOL"],
    "max_order_quote": {"testnet": 1000, "live": 100},  # largest single buy, in quote coin
    "stop_min_pct": 1.0,            # a stop-loss must be at least this far below the price
    "stop_max_pct": 15.0,           # ...and at most this far
    "proposal_ttl_minutes": 60,     # a proposal not approved within this time expires
    "min_practice_days": 14,        # days of testnet trading before go-live is allowed
    "live_started_at": None,
}

RECV_WINDOW = 10000
HTTP_TIMEOUT = 20


class AssistantError(Exception):
    """An error to show the user as plain text (no stack trace)."""


class BinanceError(AssistantError):
    def __init__(self, status: int, code: Any, msg: str):
        self.status, self.code, self.msg = status, code, msg
        super().__init__(f"Binance said: {msg} (code {code}, HTTP {status})")


# --------------------------------------------------------------------------
# Files
# --------------------------------------------------------------------------

def home() -> Path:
    p = Path(os.environ.get("CRYPTO_ASSISTANT_HOME", Path.home() / ".crypto-assistant"))
    p.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(p, 0o700)
    except OSError:
        pass
    return p


def proposals_dir() -> Path:
    p = home() / "proposals"
    p.mkdir(exist_ok=True)
    return p


def keys_path(mode: str) -> Path:
    return home() / f"keys-{mode}.json"


def journal_path() -> Path:
    return home() / "journal.jsonl"


def load_config() -> Dict[str, Any]:
    cfg = json.loads(json.dumps(DEFAULT_CONFIG))
    path = home() / "config.json"
    if path.exists():
        try:
            saved = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as e:
            raise AssistantError(f"{path} is not valid JSON: {e}")
        cfg.update(saved)
    if cfg["mode"] not in ("testnet", "live"):
        raise AssistantError(f"config mode must be 'testnet' or 'live', not {cfg['mode']!r}")
    cfg["coins"] = [c for c in cfg["coins"] if c in ALLOWED_COINS]
    return cfg


def save_config(cfg: Dict[str, Any]) -> None:
    write_private(home() / "config.json", json.dumps(cfg, indent=2))


def write_private(path: Path, text: str) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)
    try:
        os.chmod(path, 0o600)
    except OSError:
        pass


def load_keys(mode: str) -> Tuple[str, str]:
    path = keys_path(mode)
    if not path.exists():
        raise AssistantError(
            f"No {mode} API key saved yet. In your own terminal (not in Claude) run:\n"
            f"    python3 assistant.py setup-keys {mode}"
        )
    data = json.loads(path.read_text(encoding="utf-8"))
    return data["api_key"], data["secret_key"]


def append_journal(entry: Dict[str, Any]) -> None:
    entry = dict(entry, logged_at=now_iso())
    with open(journal_path(), "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")
    try:
        os.chmod(journal_path(), 0o600)
    except OSError:
        pass


def read_journal() -> List[Dict[str, Any]]:
    if not journal_path().exists():
        return []
    out = []
    for line in journal_path().read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except ValueError:
                pass
    return out


# --------------------------------------------------------------------------
# Small helpers
# --------------------------------------------------------------------------

def now_ms() -> int:
    return int(time.time() * 1000)


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def parse_iso(s: str) -> dt.datetime:
    return dt.datetime.fromisoformat(s)


def D(x: Any) -> Decimal:
    return Decimal(str(x))


def floor_to_step(value: Decimal, step: Decimal) -> Decimal:
    if step <= 0:
        return value
    return (value / step).to_integral_value(rounding=ROUND_DOWN) * step


def fmt_num(x: Any, places: int = 2) -> str:
    if x is None:
        return "unsure"
    return f"{float(x):,.{places}f}"


def fmt_qty(x: Any) -> str:
    d = D(x).normalize()
    s = format(d, "f")
    return s


def fmt_pct(x: Optional[float]) -> str:
    if x is None:
        return "unsure"
    return f"{x:+.2f}%"


def pct(a: float, b: float) -> Optional[float]:
    if not b:
        return None
    return (a - b) / b * 100.0


def symbol_for(coin: str, quote: str) -> str:
    return f"{coin}{quote}"


def check_coin(coin: str, cfg: Dict[str, Any]) -> str:
    coin = coin.upper()
    if coin not in cfg["coins"]:
        raise AssistantError(f"Only {', '.join(cfg['coins'])} are allowed, not {coin}.")
    return coin


# --------------------------------------------------------------------------
# Talking to Binance
# --------------------------------------------------------------------------

def http_json(method: str, url: str, headers: Optional[Dict[str, str]] = None) -> Any:
    req = urllib.request.Request(url, method=method, headers=headers or {})
    req.add_header("User-Agent", f"crypto-assistant/{VERSION}")
    try:
        with urllib.request.urlopen(req, timeout=HTTP_TIMEOUT) as resp:
            body = resp.read().decode("utf-8")
            return json.loads(body) if body else {}
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        try:
            data = json.loads(body)
            code, msg = data.get("code"), data.get("msg", body)
        except ValueError:
            code, msg = None, body[:300]
        if e.code in (418, 429):
            msg = "Too many requests, Binance asks us to slow down. Wait a few minutes. " + str(msg)
        raise BinanceError(e.code, code, str(msg))
    except urllib.error.URLError as e:
        raise AssistantError(f"Could not reach {urllib.parse.urlsplit(url).netloc}: {e.reason}")
    except (TimeoutError, OSError) as e:
        raise AssistantError(f"Network problem talking to {urllib.parse.urlsplit(url).netloc}: {e}")


def sign(query: str, secret: str) -> str:
    return hmac.new(secret.encode("utf-8"), query.encode("utf-8"), hashlib.sha256).hexdigest()


class Exchange:
    """Signed access to one Binance venue: the testnet or the live exchange."""

    def __init__(self, mode: str, api_key: Optional[str] = None, secret: Optional[str] = None):
        self.mode = mode
        self.base = TESTNET_URL if mode == "testnet" else LIVE_URL
        self.api_key = api_key
        self.secret = secret
        self._offset: Optional[int] = None
        self._info: Dict[str, Dict[str, Any]] = {}

    # -- plumbing --
    def public(self, path: str, params: Optional[Dict[str, Any]] = None) -> Any:
        q = urllib.parse.urlencode(params or {})
        return http_json("GET", f"{self.base}{path}" + (f"?{q}" if q else ""))

    def time_offset(self) -> int:
        if self._offset is None:
            before = now_ms()
            server = self.public("/api/v3/time")["serverTime"]
            after = now_ms()
            self._offset = int(server - (before + after) / 2)
        return self._offset

    def signed(self, method: str, path: str, params: Optional[Dict[str, Any]] = None) -> Any:
        if not self.api_key or not self.secret:
            raise AssistantError("No API key loaded.")
        p = dict(params or {})
        p["recvWindow"] = RECV_WINDOW
        p["timestamp"] = now_ms() + self.time_offset()
        q = urllib.parse.urlencode(p)
        q += "&signature=" + sign(q, self.secret)
        return http_json(method, f"{self.base}{path}?{q}", {"X-MBX-APIKEY": self.api_key})

    # -- reading --
    def symbol_info(self, symbol: str) -> Dict[str, Any]:
        if symbol not in self._info:
            data = self.public("/api/v3/exchangeInfo", {"symbol": symbol})
            syms = data.get("symbols") or []
            if not syms:
                raise AssistantError(f"{symbol} is not listed on the {self.mode} exchange.")
            self._info[symbol] = syms[0]
        return self._info[symbol]

    def filters(self, symbol: str) -> Dict[str, Dict[str, Any]]:
        return {f["filterType"]: f for f in self.symbol_info(symbol)["filters"]}

    def price(self, symbol: str) -> Decimal:
        return D(self.public("/api/v3/ticker/price", {"symbol": symbol})["price"])

    def account(self) -> Dict[str, Any]:
        return self.signed("GET", "/api/v3/account", {"omitZeroBalances": "true"})

    def balances(self) -> Dict[str, Dict[str, Decimal]]:
        out = {}
        for b in self.account().get("balances", []):
            out[b["asset"]] = {"free": D(b["free"]), "locked": D(b["locked"])}
        return out

    def open_orders(self, symbol: str) -> List[Dict[str, Any]]:
        return self.signed("GET", "/api/v3/openOrders", {"symbol": symbol})

    def my_trades(self, symbol: str) -> List[Dict[str, Any]]:
        """Every trade on this pair, oldest first (pages of 1000)."""
        trades: List[Dict[str, Any]] = []
        from_id = 0
        for _ in range(100):  # safety bound: 100,000 trades
            page = self.signed("GET", "/api/v3/myTrades",
                               {"symbol": symbol, "fromId": from_id, "limit": 1000})
            trades.extend(page)
            if len(page) < 1000:
                break
            from_id = page[-1]["id"] + 1
        return trades

    def api_restrictions(self) -> Dict[str, Any]:
        """Live only: what this API key is allowed to do (not on the testnet)."""
        return self.signed("GET", "/sapi/v1/account/apiRestrictions")

    # -- writing (only ever called from the approve command) --
    def new_order(self, params: Dict[str, Any]) -> Dict[str, Any]:
        return self.signed("POST", "/api/v3/order", params)

    def cancel_order(self, symbol: str, order_id: int) -> Dict[str, Any]:
        return self.signed("DELETE", "/api/v3/order", {"symbol": symbol, "orderId": order_id})


def market_public(path: str, params: Dict[str, Any]) -> Any:
    """Real-market public data, trying each market-data host in turn."""
    last: Optional[Exception] = None
    q = urllib.parse.urlencode(params)
    for base in MARKET_DATA_URLS:
        try:
            return http_json("GET", f"{base}{path}?{q}")
        except AssistantError as e:
            last = e
    raise AssistantError(f"Real-market data unavailable: {last}")


# --------------------------------------------------------------------------
# Market analysis (real market, public data)
# --------------------------------------------------------------------------

def sma(values: List[float], n: int) -> Optional[float]:
    if len(values) < n:
        return None
    return sum(values[-n:]) / n


def analyse_coin(coin: str, quote: str, now: Optional[int] = None) -> Dict[str, Any]:
    symbol = symbol_for(coin, quote)
    now = now or now_ms()
    t24 = market_public("/api/v3/ticker/24hr", {"symbol": symbol})
    daily = market_public("/api/v3/klines", {"symbol": symbol, "interval": "1d", "limit": 231})
    week = market_public("/api/v3/klines", {"symbol": symbol, "interval": "1h",
                                            "startTime": now - 7 * 24 * 3600 * 1000, "limit": 1})
    return compute_coin_stats(coin, quote, t24, daily, week, now)


def compute_coin_stats(coin: str, quote: str, t24: Dict[str, Any], daily: List[List[Any]],
                       week: List[List[Any]], now: int) -> Dict[str, Any]:
    price = float(t24["lastPrice"])
    closed = [k for k in daily if int(k[6]) < now]          # finished days only
    closes = [float(k[4]) for k in closed]
    quote_vols = [float(k[7]) for k in closed]
    sma50, sma200 = sma(closes, 50), sma(closes, 200)
    week_open = float(week[0][1]) if week else None
    vol24 = float(t24["quoteVolume"])
    avg30 = sum(quote_vols[-30:]) / 30 if len(quote_vols) >= 30 else None
    notes = []
    if sma50 is None:
        notes.append("not enough history for the 50-day average")
    if sma200 is None:
        notes.append("not enough history for the 200-day average")
    if week_open is None:
        notes.append("7-day change unavailable")

    if sma50 is None or sma200 is None:
        trend = "unsure (not enough history)"
    elif price > sma50 and price > sma200:
        trend = "up: price is above both the 50-day and 200-day averages"
    elif price < sma50 and price < sma200:
        trend = "down: price is below both the 50-day and 200-day averages"
    else:
        trend = "mixed / unsure: price is between the 50-day and 200-day averages"
    cross = None
    if sma50 is not None and sma200 is not None:
        cross = ("50-day avg is still above the 200-day (a slow signal that reacts weeks late)"
                 if sma50 > sma200 else
                 "50-day avg is below the 200-day (a slow signal that reacts weeks late)")

    vol_word = "unsure"
    ratio = vol24 / avg30 if avg30 else None
    if ratio is not None:
        vol_word = "much higher than usual" if ratio >= 1.5 else \
                   "higher than usual" if ratio >= 1.15 else \
                   "lower than usual" if ratio <= 0.85 else "about normal"
    return {
        "coin": coin, "symbol": symbol_for(coin, quote), "quote": quote,
        "price": price,
        "change_24h_pct": float(t24["priceChangePercent"]),
        "change_7d_pct": pct(price, week_open) if week_open else None,
        "high_24h": float(t24["highPrice"]), "low_24h": float(t24["lowPrice"]),
        "sma50": sma50, "sma200": sma200,
        "vs_sma50_pct": pct(price, sma50) if sma50 else None,
        "vs_sma200_pct": pct(price, sma200) if sma200 else None,
        "trend": trend, "cross": cross,
        "volume_24h_quote": vol24, "avg_daily_volume_30d_quote": avg30,
        "volume_vs_30d": ratio, "volume_word": vol_word,
        "notes": notes,
    }


# --------------------------------------------------------------------------
# Profit / loss (average cost method)
# --------------------------------------------------------------------------

def cost_basis(trades: List[Dict[str, Any]], coin: str, quote: str) -> Dict[str, Any]:
    """Average-cost position from fills. Fees paid in the coin or the quote are
    counted. Fees paid in a third asset (e.g. BNB) cannot be priced here and
    are reported in `other_fees` so the report can say so."""
    qty = Decimal(0)
    cost = Decimal(0)
    realized = Decimal(0)
    other_fees: Dict[str, Decimal] = {}
    for t in sorted(trades, key=lambda t: (t.get("time", 0), t.get("id", 0))):
        q, qq = D(t["qty"]), D(t.get("quoteQty") or D(t["qty"]) * D(t["price"]))
        fee, fee_asset = D(t.get("commission", 0)), t.get("commissionAsset", "")
        is_buy = t.get("isBuyer", t.get("side") == "BUY")
        if is_buy:
            got = q - (fee if fee_asset == coin else 0)
            paid = qq + (fee if fee_asset == quote else 0)
            qty += got
            cost += paid
        else:
            avg = cost / qty if qty > 0 else Decimal(0)
            sold = min(q, qty) if qty > 0 else Decimal(0)
            received = qq - (fee if fee_asset == quote else 0)
            if fee_asset == coin:
                qty -= fee
            realized += received * (sold / q if q else 0) - avg * sold
            cost -= avg * sold
            qty -= sold
        if fee_asset not in (coin, quote) and fee > 0:
            other_fees[fee_asset] = other_fees.get(fee_asset, Decimal(0)) + fee
        if qty <= 0:
            qty, cost = Decimal(0), Decimal(0)
    return {"qty": qty, "cost": cost, "avg": (cost / qty if qty > 0 else None),
            "realized": realized, "other_fees": other_fees}


def holding_pnl(held: Decimal, price: Decimal, basis: Dict[str, Any]) -> Dict[str, Any]:
    tracked = min(held, basis["qty"])
    unknown = held - tracked if held > basis["qty"] else Decimal(0)
    out: Dict[str, Any] = {"held": held, "value": held * price, "tracked_qty": tracked,
                           "unknown_cost_qty": unknown, "avg_cost": basis["avg"],
                           "realized": basis["realized"], "other_fees": basis["other_fees"]}
    if basis["avg"] is not None and tracked > 0:
        cost = basis["avg"] * tracked
        out["unrealized"] = tracked * price - cost
        out["unrealized_pct"] = float((tracked * price - cost) / cost * 100) if cost else None
    else:
        out["unrealized"] = None
        out["unrealized_pct"] = None
    return out


# --------------------------------------------------------------------------
# Proposals
# --------------------------------------------------------------------------

def new_proposal_id() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%m%d%H%M") + "-" + secrets.token_hex(2)


def save_proposal(p: Dict[str, Any]) -> Path:
    path = proposals_dir() / f"{p['id']}.json"
    write_private(path, json.dumps(p, indent=2))
    return path


def load_proposals() -> List[Dict[str, Any]]:
    out = []
    for f in sorted(proposals_dir().glob("*.json")):
        try:
            out.append(json.loads(f.read_text(encoding="utf-8")))
        except ValueError:
            continue
    return out


def remove_proposal(pid: str) -> None:
    path = proposals_dir() / f"{pid}.json"
    if path.exists():
        path.unlink()


def is_expired(p: Dict[str, Any]) -> bool:
    return dt.datetime.now(dt.timezone.utc) > parse_iso(p["expires_at"])


def describe_proposal(p: Dict[str, Any]) -> str:
    q = p["quote"]
    if p["kind"] == "buy":
        stop = (f"stop-loss at {p['stop_price']} {q}" if p.get("stop_price")
                else f"stop-loss {p['stop_pct']}% below the buy price")
        return f"BUY {p['coin']} with {p['spend']} {q} at market, plus a {stop}"
    if p["kind"] == "sell":
        what = "ALL" if p["quantity"] == "all" else p["quantity"]
        return f"SELL {what} {p['coin']} at market"
    if p["kind"] == "stop":
        what = "ALL" if p["quantity"] == "all" else p["quantity"]
        stop = (f"{p['stop_price']} {q}" if p.get("stop_price")
                else f"{p['stop_pct']}% below the current price")
        return f"SET STOP-LOSS for {what} {p['coin']} at {stop} (replaces existing stop-losses on {p['symbol']})"
    if p["kind"] == "cancel":
        return f"CANCEL order #{p['order_id']} on {p['symbol']}"
    return p["kind"]


def cmd_propose(args: argparse.Namespace) -> int:
    cfg = load_config()
    coin = check_coin(args.coin, cfg) if args.kind != "cancel" else None
    quote = cfg["quote"]
    reason = (args.reason or "").strip()
    if not reason:
        raise AssistantError("Every proposal needs --reason: one or two plain sentences your dad can judge.")
    p: Dict[str, Any] = {
        "id": new_proposal_id(), "kind": args.kind, "mode": cfg["mode"], "quote": quote,
        "created_at": now_iso(),
        "expires_at": (dt.datetime.now(dt.timezone.utc)
                       + dt.timedelta(minutes=cfg["proposal_ttl_minutes"])).replace(microsecond=0).isoformat(),
        "reason": reason, "proposed_by": "claude" if in_agent_env() else "person",
    }
    if args.kind in ("buy", "stop"):
        if (args.stop is None) == (args.stop_pct is None):
            raise AssistantError("Give exactly one of --stop PRICE or --stop-pct PERCENT.")
        if args.stop_pct is not None and not (cfg["stop_min_pct"] <= args.stop_pct <= cfg["stop_max_pct"]):
            raise AssistantError(f"--stop-pct must be between {cfg['stop_min_pct']} and {cfg['stop_max_pct']}.")
    if args.kind == "buy":
        spend = D(args.amount)
        cap = D(cfg["max_order_quote"][cfg["mode"]])
        if spend <= 0:
            raise AssistantError("Amount must be positive.")
        if spend > cap:
            raise AssistantError(f"{spend} {quote} is above the {cfg['mode']} limit of {cap} {quote} per order "
                                 f"(set in config.json, max_order_quote).")
        p.update(coin=coin, symbol=symbol_for(coin, quote), spend=str(spend),
                 stop_price=str(D(args.stop)) if args.stop is not None else None,
                 stop_pct=args.stop_pct)
    elif args.kind in ("sell", "stop"):
        qty = "all" if str(args.amount).lower() == "all" else str(D(args.amount))
        if qty != "all" and D(qty) <= 0:
            raise AssistantError("Quantity must be positive or 'all'.")
        p.update(coin=coin, symbol=symbol_for(coin, quote), quantity=qty)
        if args.kind == "stop":
            p.update(stop_price=str(D(args.stop)) if args.stop is not None else None, stop_pct=args.stop_pct)
    elif args.kind == "cancel":
        symbol = args.coin.upper()
        allowed = [symbol_for(c, quote) for c in cfg["coins"]]
        if symbol not in allowed:
            raise AssistantError(f"Cancel needs one of {', '.join(allowed)}, not {symbol}.")
        if not str(args.amount).isdigit():
            raise AssistantError("Cancel needs the order number (digits only).")
        p.update(symbol=symbol, order_id=int(args.amount))
    save_proposal(p)
    mode_word = "PRACTICE (testnet)" if p["mode"] == "testnet" else "REAL MONEY (live)"
    print(f"Proposal {p['id']} saved [{mode_word}]: {describe_proposal(p)}")
    print(f"Reason: {reason}")
    print(f"It expires at {p['expires_at']} UTC if not approved.")
    print("NOTHING HAS BEEN ORDERED. To approve or skip it, the account owner opens their own")
    print("terminal (not Claude) and runs:  python3 assistant.py approve")
    return 0


def cmd_pending(_args: argparse.Namespace) -> int:
    props = load_proposals()
    if not props:
        print("No pending proposals.")
        return 0
    for p in props:
        state = "EXPIRED" if is_expired(p) else "waiting for approval"
        print(f"{p['id']}  [{p['mode']}]  {describe_proposal(p)}  -- {state}")
        print(f"    reason: {p['reason']}")
    return 0


def cmd_withdraw(args: argparse.Namespace) -> int:
    """Delete a proposal (safe for Claude: it only removes, never orders)."""
    path = proposals_dir() / f"{args.id}.json"
    if not path.exists():
        raise AssistantError(f"No proposal {args.id}.")
    path.unlink()
    print(f"Proposal {args.id} deleted. Nothing was ordered.")
    return 0


# --------------------------------------------------------------------------
# Human-only gate
# --------------------------------------------------------------------------

AGENT_ENV_MARKERS = ("CLAUDECODE", "CLAUDE_CODE_ENTRYPOINT", "CLAUDE_CODE_SESSION_ID", "AI_AGENT")


def in_agent_env() -> bool:
    return any(os.environ.get(k) for k in AGENT_ENV_MARKERS) or \
        any(k.startswith("CLAUDE_CODE_") for k in os.environ)


def require_human(action: str) -> None:
    """Refuse unless a person is typing at a real terminal outside Claude.

    This stops Claude (or any script) from approving by accident: Claude's
    commands run with CLAUDECODE set and without a keyboard attached. It is
    a guard rail, not a vault: see README 'What the safety does and does not do'."""
    if in_agent_env():
        raise AssistantError(
            f"'{action}' must be run by the account owner in their OWN terminal window, "
            f"not by Claude. Claude: do not try to work around this. Tell the user to open "
            f"the plain Terminal app (Mac) or Command Prompt (Windows), not a terminal inside "
            f"Claude or a code editor, and run:  python3 assistant.py {action}")
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        raise AssistantError(f"'{action}' needs a real keyboard: run it yourself in a terminal window.")


def ask(prompt: str) -> str:
    try:
        return input(prompt).strip()
    except EOFError:
        return ""


# --------------------------------------------------------------------------
# Order building (pure functions, tested)
# --------------------------------------------------------------------------

def lot_step(filters: Dict[str, Dict[str, Any]]) -> Tuple[Decimal, Decimal]:
    lot = filters.get("LOT_SIZE", {})
    return D(lot.get("stepSize", "0")), D(lot.get("minQty", "0"))


def tick(filters: Dict[str, Dict[str, Any]]) -> Decimal:
    return D(filters.get("PRICE_FILTER", {}).get("tickSize", "0"))


def min_notional(filters: Dict[str, Dict[str, Any]]) -> Decimal:
    f = filters.get("NOTIONAL") or filters.get("MIN_NOTIONAL") or {}
    return D(f.get("minNotional", "0"))


def resolve_stop(stop_price: Optional[str], stop_pct: Optional[float], ref_price: Decimal,
                 filters: Dict[str, Dict[str, Any]], cfg: Dict[str, Any]) -> Decimal:
    if stop_price:
        stop = D(stop_price)
    else:
        stop = ref_price * (Decimal(1) - D(stop_pct) / 100)
    stop = floor_to_step(stop, tick(filters))
    dist = float((ref_price - stop) / ref_price * 100)
    if stop >= ref_price:
        raise AssistantError(f"Stop-loss {stop} is not below the current price {ref_price}.")
    if dist < cfg["stop_min_pct"] or dist > cfg["stop_max_pct"]:
        raise AssistantError(f"Stop-loss {stop} is {dist:.1f}% below the price {ref_price}; the allowed range is "
                             f"{cfg['stop_min_pct']}%-{cfg['stop_max_pct']}%. Ask Claude for a new proposal.")
    return stop


def stop_order_params(symbol: str, qty: Decimal, stop: Decimal, info: Dict[str, Any],
                      filters: Dict[str, Dict[str, Any]], client_id: str) -> Dict[str, Any]:
    types = info.get("orderTypes", [])
    if "STOP_LOSS" in types:
        # becomes a market sell when the price falls to `stop`: it fills even in a fast drop
        return {"symbol": symbol, "side": "SELL", "type": "STOP_LOSS", "quantity": fmt_qty(qty),
                "stopPrice": fmt_qty(stop), "newClientOrderId": client_id}
    if "STOP_LOSS_LIMIT" in types:
        limit = floor_to_step(stop * D("0.98"), tick(filters))
        return {"symbol": symbol, "side": "SELL", "type": "STOP_LOSS_LIMIT", "timeInForce": "GTC",
                "quantity": fmt_qty(qty), "stopPrice": fmt_qty(stop), "price": fmt_qty(limit),
                "newClientOrderId": client_id}
    raise AssistantError(f"{symbol} supports no stop-loss order type here.")


def net_bought(order: Dict[str, Any], coin: str) -> Decimal:
    qty = D(order.get("executedQty", "0"))
    for f in order.get("fills", []):
        if f.get("commissionAsset") == coin:
            qty -= D(f["commission"])
    return qty


def avg_fill_price(order: Dict[str, Any]) -> Optional[Decimal]:
    q = D(order.get("executedQty", "0"))
    return D(order.get("cummulativeQuoteQty", "0")) / q if q > 0 else None


def is_stop_order(o: Dict[str, Any]) -> bool:
    return o.get("side") == "SELL" and o.get("type") in ("STOP_LOSS", "STOP_LOSS_LIMIT")


# --------------------------------------------------------------------------
# approve (human only)
# --------------------------------------------------------------------------

def live_key_safety(ex: Exchange) -> None:
    """Refuse real-money orders unless the key cannot withdraw and is IP-restricted."""
    try:
        r = ex.api_restrictions()
    except AssistantError as e:
        raise AssistantError(f"Could not check the live API key's settings, so no real-money order "
                             f"will be placed. ({e})")
    problems = []
    if r.get("enableWithdrawals") is not False:
        problems.append("withdrawals are ON (or unknown). Turn them OFF on binance.com > API Management.")
    if r.get("ipRestrict") is not True:
        problems.append("the key is NOT restricted to your IP address (or unknown). Restrict it.")
    if problems:
        raise AssistantError("Real-money orders blocked because the API key is unsafe:\n  - " + "\n  - ".join(problems))


def banner(mode: str) -> str:
    if mode == "live":
        return "*** REAL MONEY (live Binance account) ***"
    return "--- PRACTICE MONEY (Binance Spot Testnet, not real) ---"


def cmd_approve(_args: argparse.Namespace) -> int:
    require_human("approve")
    cfg = load_config()
    props = load_proposals()
    if not props:
        print("No proposals waiting. Ask Claude for its ideas first.")
        return 0
    print(banner(cfg["mode"]))
    ex = Exchange(cfg["mode"], *load_keys(cfg["mode"]))
    if cfg["mode"] == "live":
        live_key_safety(ex)
    for p in props:
        print("\n" + "=" * 70)
        print(f"Proposal {p['id']} (made {p['created_at']} UTC)")
        print(f"  {describe_proposal(p)}")
        print(f"  Reason given: {p['reason']}")
        if is_expired(p):
            print("  This proposal EXPIRED (prices may have moved). Deleted; ask Claude again if you still want it.")
            remove_proposal(p["id"])
            continue
        if p["mode"] != cfg["mode"]:
            print(f"  Made for {p['mode']} but you are now in {cfg['mode']} mode. Deleted.")
            remove_proposal(p["id"])
            continue
        try:
            plan = plan_proposal(ex, p, cfg)
        except AssistantError as e:
            print(f"  Cannot be done as proposed: {e}\n  Deleted. Nothing was ordered.")
            remove_proposal(p["id"])
            continue
        print(banner(cfg["mode"]))
        for line in plan["summary"]:
            print("  " + line)
        answer = ask("\nType YES to place this, NO to delete it, or press Enter to decide later: ")
        if answer.upper() == "NO":
            remove_proposal(p["id"])
            append_journal({"event": "rejected", "mode": cfg["mode"], "proposal": p})
            print("Deleted. Nothing was ordered.")
            continue
        if answer != "YES":
            print("Skipped for now (it will expire at %s UTC)." % p["expires_at"])
            continue
        remove_proposal(p["id"])   # removed first so it can never run twice
        execute_plan(ex, p, plan, cfg)
    return 0


def plan_proposal(ex: Exchange, p: Dict[str, Any], cfg: Dict[str, Any]) -> Dict[str, Any]:
    """Check a proposal against the exchange now and describe exactly what will happen."""
    kind, q = p["kind"], p["quote"]
    if kind == "cancel":
        orders = [o for o in ex.open_orders(p["symbol"]) if int(o["orderId"]) == int(p["order_id"])]
        if not orders:
            raise AssistantError(f"Order #{p['order_id']} is not open on {p['symbol']}.")
        o = orders[0]
        warn = []
        if is_stop_order(o):
            warn.append("WARNING: this is a stop-loss. After cancelling, those coins have NO stop-loss.")
        return {"summary": [f"Cancel {o['type']} {o['side']} {o['origQty']} @ stop {o.get('stopPrice')} "
                            f"(order #{o['orderId']})"] + warn, "order": o}

    symbol, coin = p["symbol"], p["coin"]
    info, filters = ex.symbol_info(symbol), ex.filters(symbol)
    if info.get("status") != "TRADING":
        raise AssistantError(f"{symbol} is not trading right now (status {info.get('status')}).")
    price = ex.price(symbol)
    real = None
    try:
        real = D(market_public("/api/v3/ticker/price", {"symbol": symbol})["price"])
    except AssistantError:
        pass
    step, min_qty = lot_step(filters)
    mn = min_notional(filters)
    bal = ex.balances()
    lines = [f"Price on this exchange now: {price} {q}" +
             (f"   (real market: {real} {q})" if real is not None and ex.mode == "testnet" else "")]
    if real is not None and ex.mode == "testnet" and abs(float(pct(float(price), float(real)) or 0)) > 3:
        lines.append("NOTE: testnet price differs from the real market by more than 3%. Practice fills will not "
                     "match real life.")

    if kind == "buy":
        spend = D(p["spend"])
        cap = D(cfg["max_order_quote"][cfg["mode"]])
        if spend > cap:
            raise AssistantError(f"{spend} {q} is above your limit of {cap} {q}.")
        free_q = bal.get(q, {}).get("free", Decimal(0))
        if free_q < spend:
            raise AssistantError(f"Not enough {q}: have {free_q}, need {spend}.")
        if spend < mn * 2:
            raise AssistantError(f"Too small: Binance's minimum is {mn} {q}; use at least {mn * 2} so the "
                                 f"stop-loss also fits.")
        stop = resolve_stop(p.get("stop_price"), p.get("stop_pct"), price, filters, cfg)
        est_qty = floor_to_step(spend / price, step)
        loss_at_stop = (price - stop) * est_qty
        lines += [
            f"1) BUY about {fmt_qty(est_qty)} {coin} for {spend} {q} at market price (~{price}).",
            f"2) Right after, a STOP-LOSS: if {coin} falls to {stop} {q}, sell everything just bought.",
            f"   That is {float((price - stop) / price * 100):.1f}% below today's price. Loss if hit: about "
            f"{fmt_num(loss_at_stop)} {q} plus fees (more if the price gaps down fast).",
            f"   {q} left after: about {fmt_num(free_q - spend)}.",
        ]
        return {"summary": lines, "price": price, "stop": stop, "info": info, "filters": filters}

    held_free = bal.get(coin, {}).get("free", Decimal(0))
    stops = [o for o in ex.open_orders(symbol) if is_stop_order(o)]
    locked_in_stops = sum((D(o["origQty"]) - D(o.get("executedQty", "0")) for o in stops), Decimal(0))
    available = held_free + locked_in_stops
    qty = available if p["quantity"] == "all" else D(p["quantity"])
    qty = floor_to_step(qty, step)
    if qty <= 0 or qty < min_qty:
        raise AssistantError(f"Quantity {qty} {coin} is below Binance's minimum {min_qty}.")
    if qty > available:
        raise AssistantError(f"You have {available} {coin} available, not {qty}.")
    if qty * price < mn:
        raise AssistantError(f"Worth only {fmt_num(qty * price)} {q}; Binance's minimum is {mn} {q}.")

    if kind == "sell":
        remainder = floor_to_step(available - qty, step)
        old_stop = D(stops[0]["stopPrice"]) if stops else None
        lines.append(f"SELL {fmt_qty(qty)} {coin} at market: about {fmt_num(qty * price)} {q} before fees.")
        if stops:
            lines.append(f"First cancel {len(stops)} stop-loss order(s) on {symbol}, because they lock those coins.")
            if remainder > 0 and remainder * old_stop >= mn:
                lines.append(f"Then a new stop-loss for the remaining {fmt_qty(remainder)} {coin} at {old_stop}.")
            elif remainder > 0:
                lines.append(f"WARNING: the remaining {fmt_qty(remainder)} {coin} is too small for a stop-loss.")
        return {"summary": lines, "price": price, "qty": qty, "stops": stops, "remainder": remainder,
                "old_stop": old_stop, "info": info, "filters": filters}

    if kind == "stop":
        stop = resolve_stop(p.get("stop_price"), p.get("stop_pct"), price, filters, cfg)
        if qty * stop < mn:
            raise AssistantError(f"A stop-loss on {qty} {coin} would be worth less than Binance's minimum {mn} {q}.")
        if stops:
            lines.append(f"Cancel {len(stops)} existing stop-loss order(s) on {symbol}: " +
                         ", ".join(f"#{o['orderId']} at {o.get('stopPrice')}" for o in stops))
        lines.append(f"Place a STOP-LOSS: if {coin} falls to {stop} {q}, sell {fmt_qty(qty)} {coin} at market "
                     f"({float((price - stop) / price * 100):.1f}% below now).")
        return {"summary": lines, "price": price, "qty": qty, "stop": stop, "stops": stops,
                "info": info, "filters": filters}
    raise AssistantError(f"Unknown proposal kind {kind}.")


def place_stop_with_retry(ex: Exchange, params: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    for attempt in (1, 2):
        try:
            return ex.new_order(params)
        except AssistantError as e:
            print(f"!! Stop-loss order failed (try {attempt}): {e}")
            if attempt == 1:
                time.sleep(2)
    return None


def execute_plan(ex: Exchange, p: Dict[str, Any], plan: Dict[str, Any], cfg: Dict[str, Any]) -> None:
    base_cid = "ca" + p["id"].replace("-", "")
    record: Dict[str, Any] = {"event": "executed", "mode": ex.mode, "proposal": p, "orders": []}
    try:
        if p["kind"] == "cancel":
            r = ex.cancel_order(p["symbol"], int(p["order_id"]))
            record["orders"].append(r)
            print(f"Cancelled order #{r.get('orderId')}.")
            return

        symbol, coin = p["symbol"], p["coin"]
        info, filters = plan["info"], plan["filters"]
        step, _ = lot_step(filters)

        if p["kind"] == "buy":
            buy = ex.new_order({"symbol": symbol, "side": "BUY", "type": "MARKET",
                                "quoteOrderQty": p["spend"], "newOrderRespType": "FULL",
                                "newClientOrderId": base_cid + "b"})
            record["orders"].append(buy)
            got = floor_to_step(net_bought(buy, coin), step)
            avg = avg_fill_price(buy)
            print(f"BOUGHT {buy.get('executedQty')} {coin} for {buy.get('cummulativeQuoteQty')} {p['quote']}"
                  f" (average {fmt_num(avg, 4) if avg else 'unsure'}). Status: {buy.get('status')}")
            if got <= 0:
                print("!! Nothing was filled, so no stop-loss was needed.")
                return
            stop = plan["stop"]
            stop_resp = place_stop_with_retry(ex, stop_order_params(symbol, got, stop, info, filters, base_cid + "s"))
            if stop_resp:
                record["orders"].append(stop_resp)
                print(f"STOP-LOSS placed: sell {fmt_qty(got)} {coin} if price falls to {stop}. "
                      f"(order #{stop_resp.get('orderId')})")
            else:
                record["stop_failed"] = True
                print("\n" + "!" * 70)
                print(f"!! THE BUY WENT THROUGH BUT THE STOP-LOSS DID NOT. Your {coin} is UNPROTECTED.")
                print("!! Ask Claude to propose a new stop-loss now, then run approve again,")
                print("!! or set a stop-loss yourself in the Binance app.")
                print("!" * 70)
            return

        if p["kind"] in ("sell", "stop"):
            for o in plan["stops"]:
                r = ex.cancel_order(symbol, int(o["orderId"]))
                record["orders"].append(r)
                print(f"Cancelled stop-loss #{o['orderId']}.")
            if p["kind"] == "sell":
                sell = ex.new_order({"symbol": symbol, "side": "SELL", "type": "MARKET",
                                     "quantity": fmt_qty(plan["qty"]), "newOrderRespType": "FULL",
                                     "newClientOrderId": base_cid + "x"})
                record["orders"].append(sell)
                print(f"SOLD {sell.get('executedQty')} {coin} for {sell.get('cummulativeQuoteQty')} {p['quote']}. "
                      f"Status: {sell.get('status')}")
                rem, old = plan["remainder"], plan["old_stop"]
                if plan["stops"] and rem > 0 and old is not None and rem * old >= min_notional(filters):
                    r = place_stop_with_retry(ex, stop_order_params(symbol, rem, old, info, filters, base_cid + "r"))
                    if r:
                        record["orders"].append(r)
                        print(f"New stop-loss for the remaining {fmt_qty(rem)} {coin} at {old}.")
                    else:
                        record["stop_failed"] = True
                        print(f"!! The remaining {fmt_qty(rem)} {coin} has NO stop-loss now. Ask Claude for one.")
            else:
                r = place_stop_with_retry(ex, stop_order_params(symbol, plan["qty"], plan["stop"], info, filters,
                                                                base_cid + "s"))
                if r:
                    record["orders"].append(r)
                    print(f"STOP-LOSS placed at {plan['stop']} for {fmt_qty(plan['qty'])} {coin}.")
                else:
                    record["stop_failed"] = True
                    print(f"!! No stop-loss is in place for {coin} now. Ask Claude for a new proposal.")
    except BinanceError as e:
        record["error"] = str(e)
        if e.code == -1007:
            print(f"!! Binance timed out and does not know if the order went through. Do NOT retry blindly. "
                  f"Run 'python3 assistant.py status' in a minute to see. ({e})")
        else:
            print(f"!! Order failed: {e}")
    except AssistantError as e:
        record["error"] = str(e)
        print(f"!! Order failed: {e}")
    finally:
        append_journal(record)


# --------------------------------------------------------------------------
# Report and status (safe for Claude: read-only)
# --------------------------------------------------------------------------

def portfolio(ex: Exchange, cfg: Dict[str, Any]) -> Dict[str, Any]:
    quote = cfg["quote"]
    bal = ex.balances()
    rows = []
    total = bal.get(quote, {}).get("free", Decimal(0)) + bal.get(quote, {}).get("locked", Decimal(0))
    quote_total = total
    for coin in cfg["coins"]:
        symbol = symbol_for(coin, quote)
        held = bal.get(coin, {}).get("free", Decimal(0)) + bal.get(coin, {}).get("locked", Decimal(0))
        price = ex.price(symbol)
        trades = ex.my_trades(symbol)
        basis = cost_basis(trades, coin, quote)
        row = holding_pnl(held, price, basis)
        orders = ex.open_orders(symbol)
        row.update(coin=coin, price=price, open_orders=orders,
                   protected_qty=sum((D(o["origQty"]) - D(o.get("executedQty", "0"))
                                      for o in orders if is_stop_order(o)), Decimal(0)))
        total += row["value"]
        rows.append(row)
    return {"rows": rows, "quote_total": quote_total, "total_value": total, "quote": quote}


def print_portfolio(pf: Dict[str, Any], mode: str) -> None:
    q = pf["quote"]
    print(f"\nHOLDINGS ({'PRACTICE money, testnet' if mode == 'testnet' else 'REAL money'}; "
          f"valued at this exchange's prices)")
    print(f"  {q} cash: {fmt_num(pf['quote_total'])}")
    for r in pf["rows"]:
        if r["held"] == 0 and not r["realized"] and not r["open_orders"]:
            print(f"  {r['coin']}: none")
            continue
        line = f"  {r['coin']}: {fmt_qty(r['held'])} worth {fmt_num(r['value'])} {q} at {r['price']}"
        if r["avg_cost"] is not None and r["tracked_qty"] > 0:
            line += (f" | avg cost {fmt_num(r['avg_cost'], 4)} | unrealized "
                     f"{fmt_num(r['unrealized'])} {q} ({fmt_pct(r['unrealized_pct'])})")
        print(line)
        if r["realized"]:
            print(f"      realized profit/loss from past sells on this pair: {fmt_num(r['realized'])} {q}")
        if r["unknown_cost_qty"] > 0:
            print(f"      UNSURE: cost of {fmt_qty(r['unknown_cost_qty'])} {r['coin']} is unknown "
                  f"(deposited, bought on another pair or with Convert, or testnet starting coins).")
        if r["other_fees"]:
            print("      UNSURE: fees paid in " + ", ".join(f"{fmt_qty(v)} {k}" for k, v in r["other_fees"].items())
                  + " are not included.")
        for o in r["open_orders"]:
            print(f"      open order #{o['orderId']}: {o['type']} {o['side']} {o['origQty']}"
                  + (f" stop {o['stopPrice']}" if D(o.get("stopPrice", "0")) > 0 else "")
                  + (f" limit {o['price']}" if D(o.get("price", "0")) > 0 else ""))
        tracked = r["tracked_qty"]
        if tracked > 0 and r["protected_qty"] < tracked * D("0.99"):
            print(f"      NOTE: only {fmt_qty(r['protected_qty'])} of the {fmt_qty(tracked)} {r['coin']} "
                  f"bought through trades has a stop-loss.")
    print(f"  TOTAL: about {fmt_num(pf['total_value'])} {q}")


def print_market(stats: List[Dict[str, Any]]) -> None:
    print(f"REAL MARKET (Binance public data, fetched {now_iso()} UTC)")
    for s in stats:
        q = s["quote"]
        print(f"\n{s['coin']}  {fmt_num(s['price'], 2)} {q}")
        print(f"  24h: {fmt_pct(s['change_24h_pct'])} (range {fmt_num(s['low_24h'])} - {fmt_num(s['high_24h'])})"
              f"   7d: {fmt_pct(s['change_7d_pct'])}")
        print(f"  50-day avg {fmt_num(s['sma50'])} (price {fmt_pct(s['vs_sma50_pct'])} vs it), "
              f"200-day avg {fmt_num(s['sma200'])} (price {fmt_pct(s['vs_sma200_pct'])} vs it)")
        print(f"  Trend: {s['trend']}" + (f"; {s['cross']}" if s["cross"] else ""))
        ratio = s["volume_vs_30d"]
        print(f"  Volume 24h: {fmt_num(s['volume_24h_quote'] / 1e6, 1)}M {q}, {s['volume_word']}"
              + (f" ({ratio:.2f}x the 30-day daily average)" if ratio else ""))
        for n in s["notes"]:
            print(f"  UNSURE: {n}")


def cmd_market(args: argparse.Namespace) -> int:
    cfg = load_config()
    stats = [analyse_coin(c, cfg["quote"]) for c in cfg["coins"]]
    if getattr(args, "json", False):
        print(json.dumps(stats, indent=2, default=str))
    else:
        print_market(stats)
    return 0


def cmd_report(_args: argparse.Namespace) -> int:
    cfg = load_config()
    print(f"MODE: {cfg['mode'].upper()} ({'practice money' if cfg['mode'] == 'testnet' else 'REAL MONEY'})")
    errors = []
    try:
        print_market([analyse_coin(c, cfg["quote"]) for c in cfg["coins"]])
    except AssistantError as e:
        errors.append(f"market data: {e}")
    try:
        ex = Exchange(cfg["mode"], *load_keys(cfg["mode"]))
        print_portfolio(portfolio(ex, cfg), cfg["mode"])
    except AssistantError as e:
        errors.append(f"holdings: {e}")
    props = [p for p in load_proposals() if not is_expired(p)]
    if props:
        print("\nPROPOSALS WAITING FOR APPROVAL")
        for p in props:
            print(f"  {p['id']}: {describe_proposal(p)}")
    if cfg["mode"] == "testnet":
        print("\n" + practice_summary(cfg))
    for e in errors:
        print(f"\nUNSURE / MISSING: {e}")
    return 1 if errors else 0


def cmd_status(_args: argparse.Namespace) -> int:
    cfg = load_config()
    ex = Exchange(cfg["mode"], *load_keys(cfg["mode"]))
    print(f"MODE: {cfg['mode'].upper()}")
    print_portfolio(portfolio(ex, cfg), cfg["mode"])
    entries = [e for e in read_journal() if e.get("event") == "executed"][-5:]
    if entries:
        print("\nLAST ORDERS PLACED BY THIS ASSISTANT")
        for e in entries:
            p = e["proposal"]
            flag = " (STOP-LOSS FAILED)" if e.get("stop_failed") else ""
            err = f" ERROR: {e['error']}" if e.get("error") else ""
            print(f"  {e['logged_at']} [{e['mode']}] {describe_proposal(p)}{flag}{err}")
    return 0


def practice_trades(mode: str = "testnet") -> List[Dict[str, Any]]:
    """Fills from the local journal, as myTrades-like dicts (survive testnet resets)."""
    out = []
    for e in read_journal():
        if e.get("event") != "executed" or e.get("mode") != mode:
            continue
        for o in e.get("orders", []):
            if o.get("type") != "MARKET" and not (o.get("fills")):
                continue
            for f in o.get("fills", []):
                out.append({"symbol": o.get("symbol"), "qty": f["qty"], "price": f["price"],
                            "quoteQty": str(D(f["qty"]) * D(f["price"])), "commission": f.get("commission", "0"),
                            "commissionAsset": f.get("commissionAsset", ""), "isBuyer": o.get("side") == "BUY",
                            "time": o.get("transactTime", 0), "id": f.get("tradeId", 0)})
    return out


def practice_summary(cfg: Dict[str, Any]) -> str:
    entries = [e for e in read_journal() if e.get("event") == "executed" and e.get("mode") == "testnet"]
    if not entries:
        return "PRACTICE: no practice trades yet. Day 0 of at least %d." % cfg["min_practice_days"]
    first = parse_iso(entries[0]["logged_at"])
    days = (dt.datetime.now(dt.timezone.utc) - first).days
    trades = practice_trades()
    lines = [f"PRACTICE: day {days} (started {first.date()}), {len(entries)} orders approved and placed."]
    realized_total = Decimal(0)
    for coin in cfg["coins"]:
        sym = symbol_for(coin, cfg["quote"])
        t = [x for x in trades if x["symbol"] == sym]
        if t:
            b = cost_basis(t, coin, cfg["quote"])
            realized_total += b["realized"]
            if b["qty"] > 0:
                lines.append(f"  {coin}: still holding {fmt_qty(b['qty'])} bought at avg "
                             f"{fmt_num(b['avg'], 4)} (journal)")
    lines.append(f"  Realized practice profit/loss so far: {fmt_num(realized_total)} {cfg['quote']} "
                 f"(from this computer's journal, which survives the monthly testnet wipe).")
    fails = sum(1 for e in entries if e.get("stop_failed") or e.get("error"))
    if fails:
        lines.append(f"  {fails} order(s) had problems: run 'python3 assistant.py status'.")
    return "\n".join(lines)


def cmd_journal(_args: argparse.Namespace) -> int:
    cfg = load_config()
    print(practice_summary(cfg))
    for e in read_journal()[-20:]:
        p = e.get("proposal", {})
        print(f"{e.get('logged_at')} {e.get('event'):9} [{e.get('mode')}] {describe_proposal(p) if p else ''}"
              + (f" ERROR: {e['error']}" if e.get("error") else ""))
    return 0


# --------------------------------------------------------------------------
# Setup commands (human only)
# --------------------------------------------------------------------------

def cmd_setup_keys(args: argparse.Namespace) -> int:
    require_human(f"setup-keys {args.mode}")
    mode = args.mode
    print(f"Saving your {mode.upper()} Binance API key on THIS computer only ({keys_path(mode)}).")
    print("Paste each value and press Enter. The secret will not be shown while you paste.")
    print("Never paste these into Claude or any chat.\n")
    api_key = getpass.getpass("API Key (hidden): ").strip()
    secret = getpass.getpass("Secret Key (hidden): ").strip()
    if len(api_key) < 20 or len(secret) < 20:
        raise AssistantError("Those look too short. Nothing saved; try again.")
    ex = Exchange(mode, api_key, secret)
    try:
        acct = ex.account()
    except AssistantError as e:
        raise AssistantError(f"Binance did not accept this key, so nothing was saved. ({e})")
    if not acct.get("canTrade", False):
        print("WARNING: Binance says this key/account cannot trade. Check 'Enable Spot & Margin Trading'.")
    if mode == "live":
        live_key_safety(ex)
    write_private(keys_path(mode), json.dumps({"api_key": api_key, "secret_key": secret}))
    print(f"\nSaved. Binance accepted the key ({mode}). Only your user account on this computer can read it.")
    return 0


def cmd_go_live(_args: argparse.Namespace) -> int:
    require_human("go-live")
    cfg = load_config()
    if cfg["mode"] == "live":
        print("Already in LIVE (real money) mode.")
        return 0
    entries = [e for e in read_journal() if e.get("event") == "executed" and e.get("mode") == "testnet"]
    days = 0
    if entries:
        days = (dt.datetime.now(dt.timezone.utc) - parse_iso(entries[0]["logged_at"])).days
    print(practice_summary(cfg))
    if days < cfg["min_practice_days"]:
        print(f"\nOnly {days} day(s) of practice. The plan is at least {cfg['min_practice_days']} days "
              f"(2-4 weeks). Not switching.")
        return 1
    load_keys("live")  # must exist
    ex = Exchange("live", *load_keys("live"))
    live_key_safety(ex)
    print(f"\nREAL MONEY. Largest single buy will be {cfg['max_order_quote']['live']} {cfg['quote']} "
          f"(change max_order_quote in {home() / 'config.json'}).")
    if ask("Type REAL MONEY to switch to real money: ") != "REAL MONEY":
        print("Not switched.")
        return 1
    for p in load_proposals():
        remove_proposal(p["id"])
    cfg["mode"] = "live"
    cfg["live_started_at"] = now_iso()
    save_config(cfg)
    print("Switched to LIVE. Old practice proposals deleted. To go back: python3 assistant.py practice")
    return 0


def cmd_practice(_args: argparse.Namespace) -> int:
    cfg = load_config()
    if cfg["mode"] == "testnet":
        print("Already in practice (testnet) mode.")
        return 0
    for p in load_proposals():
        remove_proposal(p["id"])
    cfg["mode"] = "testnet"
    save_config(cfg)
    print("Switched back to PRACTICE (testnet). Real-money proposals deleted.")
    return 0


def cmd_check(_args: argparse.Namespace) -> int:
    cfg = load_config()
    print(f"crypto-assistant {VERSION}, Python {sys.version.split()[0]}, data in {home()}")
    print(f"Mode: {cfg['mode']}, quote coin: {cfg['quote']}, coins: {', '.join(cfg['coins'])}")
    ok = True
    try:
        market_public("/api/v3/ping", {})
        print("Real-market data: OK")
    except AssistantError as e:
        ok = False
        print(f"Real-market data: FAILED ({e})")
    ex = Exchange(cfg["mode"])
    try:
        ex.public("/api/v3/ping")
        off = ex.time_offset()
        print(f"{cfg['mode']} exchange: reachable (clock off by {off} ms)")
        if abs(off) > 5000:
            print("  WARNING: this computer's clock is off by more than 5 seconds. Turn on automatic time.")
    except AssistantError as e:
        ok = False
        print(f"{cfg['mode']} exchange: FAILED ({e})")
    if keys_path(cfg["mode"]).exists():
        try:
            ex = Exchange(cfg["mode"], *load_keys(cfg["mode"]))
            acct = ex.account()
            print(f"API key: accepted, canTrade={acct.get('canTrade')}")
            if cfg["mode"] == "live":
                live_key_safety(ex)
                print("Live key safety: withdrawals OFF, IP-restricted: OK")
        except AssistantError as e:
            ok = False
            print(f"API key: PROBLEM ({e})")
    else:
        ok = False
        print(f"API key: not set up. Run in your own terminal: python3 assistant.py setup-keys {cfg['mode']}")
    return 0 if ok else 1


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="assistant.py", description="BTC / ETH / SOL assistant for Binance Spot.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("check", help="test the connection and the saved key").set_defaults(fn=cmd_check)
    m = sub.add_parser("market", help="real-market numbers for the morning report")
    m.add_argument("--json", action="store_true")
    m.set_defaults(fn=cmd_market)
    sub.add_parser("report", help="market + holdings + profit/loss + proposals").set_defaults(fn=cmd_report)
    sub.add_parser("status", help="holdings, open orders, last orders").set_defaults(fn=cmd_status)
    sub.add_parser("journal", help="practice scorecard and history").set_defaults(fn=cmd_journal)
    sub.add_parser("pending", help="list proposals waiting for approval").set_defaults(fn=cmd_pending)

    pr = sub.add_parser("propose", help="save an order idea for the owner to approve (orders nothing)")
    pr.add_argument("kind", choices=["buy", "sell", "stop", "cancel"])
    pr.add_argument("coin", help="BTC, ETH or SOL (for cancel: the symbol, e.g. BTCUSDT)")
    pr.add_argument("amount", help="buy: quote coin to spend; sell/stop: coin quantity or 'all'; cancel: order id")
    pr.add_argument("--stop", help="stop-loss price (buy/stop)")
    pr.add_argument("--stop-pct", type=float, help="stop-loss this many percent below the price (buy/stop)")
    pr.add_argument("--reason", required=True, help="why, in plain words")
    pr.set_defaults(fn=cmd_propose)

    w = sub.add_parser("withdraw", help="delete a proposal (orders nothing)")
    w.add_argument("id")
    w.set_defaults(fn=cmd_withdraw)

    sub.add_parser("approve", help="OWNER ONLY, in your own terminal: approve or reject proposals"
                   ).set_defaults(fn=cmd_approve)
    k = sub.add_parser("setup-keys", help="OWNER ONLY: save a Binance API key on this computer")
    k.add_argument("mode", choices=["testnet", "live"])
    k.set_defaults(fn=cmd_setup_keys)
    sub.add_parser("go-live", help="OWNER ONLY: switch to real money after practice").set_defaults(fn=cmd_go_live)
    sub.add_parser("practice", help="switch back to testnet practice").set_defaults(fn=cmd_practice)
    return ap


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.fn(args)
    except AssistantError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        print("\nStopped. Nothing further was done.", file=sys.stderr)
        return 130


if __name__ == "__main__":
    sys.exit(main())
