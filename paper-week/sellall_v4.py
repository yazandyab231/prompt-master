"""Wed 12-30 15:51 (test 2, rules v4): sell every paper position at the live price.
Run from /home/user/prompt-master/paper-week. Pass --dry to only print prices."""
import json, subprocess, sys, urllib.request

P = "/root/.claude/plugins/cache/prompt-master/day-trader-skill/2.0.0"
dry = "--dry" in sys.argv


def live(t):
    r = urllib.request.Request(
        f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=1d&interval=1m",
        headers={"User-Agent": "Mozilla/5.0"})
    m = json.load(urllib.request.urlopen(r, timeout=20))["chart"]["result"][0]["meta"]
    return round(m["regularMarketPrice"], 2)


pos = json.load(open("positions.json"))["positions"]
rows, total_pnl = [], 0.0
for p in pos:
    px = live(p["symbol"])
    pnl = round((px - p["entry"]) * p["qty"], 2)
    total_pnl += pnl
    rows.append((p["symbol"], p["qty"], p["entry"], px, pnl))
    if not dry:
        out = subprocess.run(
            ["python3", "-I", f"{P}/trader-broker/ticket.py", "fill", "--symbol", p["symbol"],
             "--side", "sell", "--qty", str(p["qty"]), "--price", str(px)],
            capture_output=True, text=True)
        print(out.stdout.strip().splitlines()[-1] if out.stdout.strip() else out.stderr.strip())
        if out.returncode != 0:
            sys.exit(f"fill failed for {p['symbol']}")

spy = live("SPY")
for r in rows:
    print("| %s | %d | %.2f | %.2f | %+.2f |" % r)
print("price P&L on these lots %+.2f" % total_pnl)
print("SPY", spy, "bench", round(7.0460 * spy, 2))
if not dry:
    json.dump({"positions": []}, open("positions.json", "w"), indent=2)
    cash = json.load(open("trader/portfolio.json"))["cash"]
    print("cash after", cash, "pct", round((cash / 5000 - 1) * 100, 2), "ahead", round(cash - 7.0460 * spy, 2))
