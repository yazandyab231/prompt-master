"""Test 2 (rules v4) check: stops, news and value for every position in positions.json.

    python3 -I check_v4.py [--hours 6] [--no-news]

Prints each position's stop status (bracket_check.py from its entry), the news on the holdings
since --hours ago, and the account (cash + positions) against $5,000 and the SPY benchmark
(7.0460 shares bought at 709.62 on 12-17 09:52). Changes nothing: stop fills and sales are
recorded by hand with ticket.py fill, as the README says.
"""
import argparse
import json
import os
import subprocess
import urllib.request

P = "/root/.claude/plugins/cache/prompt-master/day-trader-skill/2.0.0"
BENCH_SHARES = 7.0460
here = os.path.dirname(os.path.abspath(__file__))


def price(sym):
    r = urllib.request.Request(
        f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?range=1d&interval=1m",
        headers={"User-Agent": "Mozilla/5.0"})
    m = json.load(urllib.request.urlopen(r, timeout=20))["chart"]["result"][0]["meta"]
    return m["regularMarketPrice"], m["chartPreviousClose"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=int, default=6)
    ap.add_argument("--no-news", action="store_true")
    ap.add_argument("--state", default="/tmp/claude-0/s/547379249744/scratchpad/news-v4.json")
    a = ap.parse_args()
    os.chdir(here)
    pos = json.load(open("positions.json"))["positions"]
    for p in pos:
        out = subprocess.run(["python3", "-I", "bracket_check.py", p["symbol"], p["time"], str(p["stop"]),
                              "999999", p["date"]], capture_output=True, text=True)
        print((out.stdout.strip().splitlines() or [out.stderr.strip()])[-1])
    if pos and not a.no_news:
        os.makedirs(os.path.dirname(a.state), exist_ok=True)
        out = subprocess.run(["python3", "-I", f"{P}/trader-news/news.py", "--tickers", *[p["symbol"] for p in pos],
                              "--no-sec", "--hours", str(a.hours), "--state", a.state], capture_output=True, text=True)
        print("\n".join(l for l in out.stdout.splitlines() if not l.startswith("      ")))
    cash = json.load(open("trader/portfolio.json"))["cash"]
    total, prev, parts = cash, cash, []
    for p in pos:
        px, pc = price(p["symbol"])
        total += p["qty"] * px
        prev += p["qty"] * pc
        parts.append(f"{p['symbol']} {px:.2f} ({(px / p['entry'] - 1) * 100:+.1f}%)")
    spy, _ = price("SPY")
    bench = BENCH_SHARES * spy
    print(", ".join(parts))
    print(f"account {total:.2f} ({(total / 5000 - 1) * 100:+.2f}%), today {total - prev:+.2f}; "
          f"SPY {spy:.2f} bench {bench:.2f} ({(bench / 5000 - 1) * 100:+.2f}%); ahead {total - bench:+.2f}")


if __name__ == "__main__":
    main()
