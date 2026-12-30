# Trade log: $5,000 pretend account (one month, to Fri 2026-12-11)

Start: $5,000.00 cash on Thu 2026-11-12. Prices are free, delayed Yahoo quotes.

| # | date | stock | shares | buy | stop | target | sell | result | why |
|---|------|-------|--------|-----|------|--------|------|--------|-----|
| 1 | 11-12 | JNJ | 13 | 286.01 @ 12:30 | 283.74 | 290.46 | 283.74 @ 13:40 (stop) | -$29.51 | fresh 15-min opening-range breakout at 12:20; time machine avg R +0.14 (sim) / +0.17 (31 real past fires) |

## Thu 2026-11-12

- 12:24 ORB scan, 5,928 stocks: 139 broke their opening range, almost all at 9:50 to 11:50 (stale by 12:30).
  Fresh: JNJ 12:20, MRK 12:10 (MRK already slipped back under its trigger).
- JNJ news: +2.0% on the day; company items only (device investments), no halt, lawsuit or surprise.
- JNJ plan: entry 285.98, stop 283.74 (range midpoint), target 290.46 (2R), risk 2.24/share.
  Time machine to 15:55: target first 1.3%, stop first 11.9%, neither 86.8%, green 57.1%, avg R +0.137.
  History 31 fires: 6 target, 13 stop, 12 neither, avg R +0.167. Verdict leans to the stop among the
  replays that hit a side; most replays hit neither. Both averages positive → taken under the rule.
- Size 13 shares (position cap binds), risk check PASS, max loss $29.12 at plan, $29.51 at the fill.
- Bought 13 JNJ at 286.01 (12:30). Cash $1,281.87.
- Today: 1 of 3 entries, $29.51 of $150 max loss used.
- 12:47 check: JNJ open, last 285.05 (-$12.48 unrealized); stop and target not touched. Holding; no new entry (one position at a time).
- 13:17 check: JNJ open, last 284.49 (-$19.76 unrealized); stop 283.74 not touched. Holding.
- 13:47 check: JNJ's 13:40 bar touched the stop → sold 13 at 283.74. Loss -$29.51 (the planned max loss). Cash $4,970.49.
- 13:48 ORB rescan: 145 breakouts, freshest ADBE at 13:40, but by 13:53 it closed back under its level (239.97 < 240.00): failed breakout, no trade.
- Today so far: 1 of 3 entries, $29.51 of $150 max loss used. Result -$29.51.
- 14:17 ORB rescan: 143 breakouts, newest still ADBE at 13:40 (already failed). No fresh breakout since → no trade.
- 14:47 ORB rescan: 139 breakouts, nothing new since 13:40 → no trade.
- 15:18 ORB rescan: fresh UNH breakout at 15:15 (405.89 over 405.72). News: routine (board appointment, valuation pieces).
  Plan at 405.92: stop 402.85, target 412.06 (2R). Time machine to 15:55: target 0.0%, stop 4.8%, neither 95.2%, avg R +0.008;
  history 31 fires: 4 target, 18 stop, 9 neither, avg R -0.354 → history negative → NO TRADE (rule: both averages > 0).

**Day 1 summary (Thu 11-12):** 1 trade, 0 wins, 1 loss. Result -$29.51. Cash $4,970.49 (-0.59% vs $5,000).
- What happened: started at 12:23, after the morning breakouts (most fired 9:50 to 10:00). Took JNJ's fresh 12:20
  breakout; its 13:40 bar hit the stop. Loss = exactly the planned max loss, so sizing and the stop worked.
  JNJ at 15:34 is 284.88, still under the 286.01 entry: holding would have lost ~$15 instead of $29.51.
- Skipped: ADBE (breakout failed before entry), UNH (history of this setup on UNH is negative, avg R -0.354).
- Fix: the 'after opening range' check moved from 09:48 to 09:52 (the first breakout bar closes at 09:50,
  so 09:48 could never see one). The morning breakouts are the strategy's main window.
- Lesson: a JNJ history of 6 targets vs 13 stops (avg R +0.17) was only barely positive. Positive average R from
  a few big winners still means most single trades lose. Rule kept as approved; watch whether it holds up.
- 15:51 flat-by-close check: no open position, nothing to sell. Day 1 final: cash $4,970.49, -$29.51.

**Rules v2 from Fri 11-13** (owner: "hold stocks if you want, any rule, just make money"): swing trades up to 5 days,
proven on 2 years of each stock's own daily bars against a buy-every-day baseline; $100 risk a trade, max 3 positions.
See README. Day trades keep the v1 rules.

**Preview for Fri 11-13** (daily scan after Thursday's close, 203 setups; top 16 by trading value backtested):
- PASS APP bull_flag n=16 win 81% avg R +0.79 (baseline +0.07): plan from 393.68, stop 343.39, risk 50.29 → 1 share. Small sample.
- PASS AMD breakout_20d n=85 win 60% avg R +0.44 (baseline +0.17): from 585.30, stop 496.07, risk 89.22 → 1 share.
- PASS COST breakout_20d n=61 win 53% avg R +0.14 (baseline +0.04): from 1,092.21, stop 1,049.23, risk 42.97 → 2 shares.
- Marginal: XEL edge +0.016 (too small to matter). Failed (no edge over baseline): ABT (n=11), PGR, JNJ, LOW, AVGO,
  FISV, CEG, BRK.B, CVS, ANET, VRT; MCD's bull flag did not fire under the backtest's rule.
- Wide 2xATR stops at $100 risk mean small positions (1 to 2 shares). The 08:44 run redoes this with news before buying.

**Test extended to one month** (owner, 11-12 evening): ends at the close on Fri 2026-12-11, weekly report every
Friday from 11-20. NVDA put on watch (CEO resigned 11-12, earnings due): no entry before earnings; see README.
TTWO put on watch (owner's idea, GTA VI launches 11-19): buy only on a setup that passes the v2 proof; see README.

**Deep scan for Fri 11-13** (run 02:00 NY on Thursday's closes; owner asked to cover thousands of stocks every morning):
- Market: SPY 757.12 and QQQ 688.17 both BELOW their 50-day averages (QQQ -5.6% in a month): weak tape, stricter rules.
- 1,342 liquid stocks analyzed in 164 s; a setup fired on 162; 44 passed the v2 proof.
- BUY at 09:52 if within 2% of the last close: **PCOR** bull_flag (n=24, win 75%, avg R +0.56, edge +0.55, t 3.29;
  close 77.23, stop 70.89, 15 shares), **AMD** breakout_20d (n=85, avg R +0.44, edge +0.26, t 3.13; close 585.30,
  stop 496.07, 1 share; +5.9% on 11-12), **LTH** bull_flag (n=31, win 74%, avg R +0.21, edge +0.13, t 2.90; close 45.54,
  stop 41.19, 22 shares).
- Alternates: **YOU** bull_flag (t 2.72, edge +0.26, close 56.79, stop 50.01, 14 shares), then VIRT, PTRN.
- Dropped: CART (pending merger with DoorDash: trades on the deal, not the chart), APP and TTI and LVS (below their
  200-day average in a weak market), OGN (ATR 0.3%: price pinned, likely a deal), LQDA/ATI/CAH (edge under +0.10),
  COST (t 1.27, too little evidence). News on PCOR, LTH, YOU: nothing material in 96 h.

**Overnight research (11-13, 02:00 to 03:30 NY) → rules v3.** Full write-up: research/FINDINGS.md.
- 5-year study of 1,293 stocks (~966k stock-days): none of the chart setups beat SPY in both halves.
- The v2 per-stock proof did not predict anything (passed +0.08% vs failed -0.02%, both noise). v2 retired;
  the PCOR / AMD / LTH plan above is CANCELLED.
- Of four published strategies, only 12-1 momentum beat SPY in both halves (+0.60% / +1.52% a month).
- **v3 plan for Fri 11-13 09:52** (6 equal slots of ~$745, whole shares, hold to 12-11, -20% disaster stop):
  MRNA 3 sh (Moderna, biotech, 12-1 mom +757%, close 231.35), ERAS 47 sh (Erasca, biotech, +523%, 15.78),
  ECO 8 sh (Okeanis Eco Tankers, shipping, +171%, 87.67), VSXY 7 sh (Victoria's Secret, retail, +153%, 104.63),
  AMD 1 sh (chips, +140%, 585.30), RXO 26 sh (trucking, +136%, 28.30). Alternates: GEO, SN, CNC.
  Skipped: FOSL and EVC (under $50M a day), ETON / ORKA / TNGX / AMLX (a third biotech).
  News: MRNA raised its 2026 revenue outlook and targets a 2027 cancer-therapy launch (11-12); nothing material
  found for the others. VSXY usually reports quarterly results in early December, inside the hold.
- **Benchmark:** $5,000 in SPY at the 11-12 close = 6.6040 shares at 757.12.
- Crash guard added (owner asked for the fix): SPY below its 200-day average → sell the 3 worst, hold cash; back above
  2 days in a row → refill. SPY 757.12 vs 200-day 731.62 on 11-12 (guard not active).

## Fri 2026-11-13

- 08:44 pre-market check left no trace (the scheduled run did not reach this chat); news check done at 10:00 instead.
- News before buying: AMD -8% and ERAS -6% this morning. AMD falls with the whole chip sector after Nvidia's CEO
  exit (no company-specific event); ERAS has no news (volatile small biotech); MRNA issued a cost outlook (-0.3%).
  No merger, halt or legal shock → all six bought under v3.
- **Bought 10:00 (v3 momentum portfolio), stop = entry x 0.80, hold to 12-11:**

| stock | shares | entry | cost | stop |
|-------|--------|-------|------|------|
| MRNA (Moderna, biotech) | 3 | 230.72 | 692.16 | 184.57 |
| ERAS (Erasca, biotech) | 50 | 14.81 | 740.50 | 11.84 |
| ECO (Okeanis Eco Tankers, shipping) | 8 | 86.99 | 695.92 | 69.59 |
| VSXY (Victoria's Secret, retail) | 6 | 106.86 | 641.16 | 85.48 |
| AMD (chips) | 1 | 537.26 | 537.26 | 429.80 |
| RXO (trucking) | 26 | 28.40 | 738.40 | 22.72 |

- Invested $4,045.40, cash $925.09. Account $4,970.49 at entry. SPY 753.80 (benchmark 6.6040 sh = $4,978.10).
- The 08:44 pre-market run fired 79 minutes late (10:03). The 10:00 news check already covered it; stop check: all six open.
- 15:33 Fri 11-13 summary: account $4999.36 (-0.64 vs $5,000): positions $4074.27 + cash $925.09. MRNA -3.4%, ERAS +6.8%, ECO +2.1%, VSXY -0.8%, AMD -1.2%, RXO -0.0%.
  SPY 752.58 vs 200-day 731.91 → crash guard off (SPY above its 200-day). Benchmark (6.6040 SPY) $4970.04 (-29.96): account ahead by $29.32.

## Sun 2026-11-15: crypto allowed by the owner

5-year test (15 big coins, 2021-11 to 2026-11, weekly, two halves):
- BTC buy & hold -1.0% / +19.6% (worst drops -75% / -52%); BTC only above its 50-day +31.7% / +11.7% (worst -53% / -35%).
- ETH buy & hold -35.3% / -27.7%; ETH only above its 50-day -15.7% / +36.7%.
- Top-3 coin momentum +40.8% / -56.4% (worst -85%): rejected. Equal weight all 15: +2.0% / -24.6%.
- Now: BTC 64,520 (50-day 79,739, 200-day 72,918, -20.8% in a month, -33% off its 1-year high); ETH 1,813 (50-day 2,378,
  200-day 2,142, -25.1% in a month). Both below their 50-day → the rule says no crypto now. Checked every pre-market.

## Mon 2026-11-16

- 08:46 pre-market: all six open, none near its -20% stop. News (72 h): Nvidia reports earnings Tue 11-17 (chip-sector event
  for AMD; NVDA watch item: earnings date found, but NVDA is far from the momentum list, so no entry either way); BofA
  downgraded VSXY while raising its target; MRNA -12% last week, CEO wants an FDA filing before year-end; ECO held its Q3
  call 11-13. No merger, halt or legal shock → hold all. Crypto: BTC 64,387 < 50-day 79,354, ETH 1,806 < 2,360 → stay out.
- 15:33 Mon 11-16 summary: account $4863.35 (-136.65 vs $5,000): positions $3938.26 + cash $925.09. MRNA -6.6%, ERAS +1.9%, ECO -2.5%, VSXY -4.1%, AMD -6.1%, RXO +0.1%.
  SPY 739.15 vs 200-day 732.15 → crash guard off (SPY above its 200-day). Benchmark (6.6040 SPY) $4881.35 (-118.65): account behind by $18.00.

## Tue 2026-11-17

- 01:50 owner asked for minute-by-minute news: news_watch.py started (every holding's Yahoo headlines each minute,
  prices every 5 minutes; wakes Claude on material news or an 8%+ move). Reaction rules in README step 0.
- 03:45 watcher run 1 quiet (one routine AMD article). Restarted.
- 05:30 EVENT news AMD: "US Stock Futures Edge Lower After Tech Sell-Off: NVDA Earnings, AMD ... In Focus" (Stocktwits).
  Context: 04:09 "Trump's Tighter Chip Rules Sink AMD and Broadcom, Not Just Nvidia" (TIKR); AMD closed Mon 504.37
  (-6.1% from entry 537.26), pre-market 502.48 (-0.4%); stop 429.80 is 14.5% below. Sector/policy news: no sale (rule).
  The 04:09 headline was logged but not flagged ("sink" was not a material word): added sink/sank/slump/curb.
- 07:25 watcher run quiet (Moderna valuation piece; Tepper sold AMD last quarter, a 13F, old news). Restarted.
- 07:44 EVENT news AMD: "AMD's Long-Term Prospects Remain Strong Despite Recent Stock Slump": opinion, a false alarm from
  the new word "slump". No action.
- 08:35 EVENT news RXO: "RXO's Latest Curve Freight Market Forecast Marks the Tenth Consecutive Quarter of Spot Rate
  Inflation": RXO's routine industry report, not company guidance. No action. (Also AMD: BofA sees 39% upside; opinion.)
- 08:45 PRE-MARKET (v3). Watcher running. Stop check: all 6 OPEN (MRNA 215.27, ERAS 15.11, ECO 84.83, VSXY 101.85,
  AMD 504.28, RXO 28.35; nearest stop AMD, 14.8% away). News 24h: nothing material (no deal, halt, legal, guidance) on any
  holding; AMD only opinion/13F/analyst pieces, RXO its freight report; nothing on ERAS, ECO, VSXY. No empty slot, no refill.
  Crypto: BTC 64,879 < 50-day 78,991; ETH 1,821 < 2,343 -> no crypto. SPY 739.95 > 200-day 732.16 (+1.1%): crash guard off.
  Account $4,857.52 (cash 925.09) = -$142.48; SPY benchmark $4,886.63 -> behind by $29.11.
  Watch items (background only, not v3 trades): NVDA earnings this week; TTWO GTA VI launch Thu 11-19.
- 09:53 ENTRIES check: watcher running; all 6 OPEN (MRNA 207.54 -3.7% today, ERAS 15.02, ECO 85.02, VSXY 103.66, AMD 503.28,
  RXO 28.50). Nothing planned, no trades. Account $4,845.11.
- 11:26 EVENT news MRNA: "Moderna's INT Outlook Strengthens After Phase 3 Melanoma Data, Morgan Stanley Says": analyst
  note on trial data, positive. Rule: no discretionary trade. MRNA 209.03 -2.9% on the day.
- 14:27 AMD: "AMD Stocks Decrease 1.62% as New US Rule Requires Licenses for Five Chip Hubs": policy news, no sale
  (rule). Not flagged by the watcher: added "licens" to its words.
- 14:51 EVENT move ERAS -8.0% today (13.90; entry 14.81 = -6.1%; stop 11.84 is 14.8% below). No new headline today (latest:
  Mon 13:01 "Erasca to Host Virtual Investor Event..."); biotech XBI -0.9%, IBB -0.9%; no halt. Rule: no sale on a move.
- 15:33 DAILY SUMMARY: all 6 OPEN, no stop hit. SPY live 730.92 vs 200-day 732.33 (incl. today; 732.16 through Mon): 0.19% BELOW.
  **CRASH GUARD: sell the 3 worst at 15:51** (now MRNA -10.8%, AMD -8.5%, VSXY -8.0% since entry; ERAS -6.2% next).
  The 15:51 check re-checks SPY (nearest reading to the close): sell only if SPY is still below its 200-day then.
  Account $4,747.28 = -$252.72 vs $5,000 (today -$110.24). SPY benchmark $4,827.00 (-$173.00) -> behind by $79.72.
- 15:51 CRASH GUARD SALES (SPY re-checked 729.79 < 200-day 732.33): sold the 3 worst since entry at the live price.
  | sym | qty | entry | exit | P&L |
  |---|---|---|---|---|
  | MRNA | 3 | 230.72 | 206.28 | -73.32 |
  | AMD | 1 | 537.26 | 490.72 | -46.54 |
  | VSXY | 6 | 106.86 | 98.76 | -48.60 |
  Realized -$168.46. Cash $2,627.21. Left: ERAS 50, ECO 8, RXO 26. Guard state in trader/state/crashguard.json.
  Account $4,739.09 at 15:51. Refill (fresh momentum_pick.py) only after SPY closes above its 200-day 2 days in a row.
- 18:49 ERAS: "Erasca Enters into Clinical Collaboration with Bristol Myers Squibb to Evaluate ERAS-0015 in Clinical Study
  with Navlimetostat": a trial partnership, not a buyout. No sale (rule). Logged but not flagged: added collaborat/partnership.
- ~19:50 the cloud machine restarted; the watcher stopped and was restarted at 19:57.

## Wed 2026-11-18

- Overnight: watcher runs ending 21:52, 23:48, 01:44, 05:10, 07:06 all quiet; restarted each time. The cloud machine
  restarted twice more (~01:45 and ~03:10); watcher restarted at 01:45 and 03:15. The 08:45 news check covers the gaps.
- 08:45 pre-market: all three open (Tue closes ERAS 13.89 vs stop 11.84, ECO 84.93 vs 69.59, RXO 28.68 vs 22.72).
  Pre-market: ERAS 14.63 (+5.3%), ECO 85.80 (+1.0%), RXO 28.49 (-0.7%), SPY 734.99 (+0.3%). News (24 h): ERAS-BMS
  collaboration (06:43 repeat on InvestorsHub), RXO says truckload spot rates are not entering deflation (industry
  comment), ECO none. No deal, halt or legal news → hold all. Watch: NVDA pre-market 160.15 vs close 155.46 (+3.0%),
  background only. Crypto: BTC 63,940 < 50-day 78,597, ETH 1,791 < 2,326 → stay out.
- Crash guard: SPY's official Tue close was 732.44, just above its 200-day 732.34 (+0.01%). It was 729.79 at 15:51
  and jumped in the last minutes (730.05 at 15:50 → 732.39 at 15:55). The guard sold on the 15:51 reading as the rule
  says, then the close landed above the line: the whipsaw risk flagged at the time. (On dividend-adjusted closes the
  200-day is 729.79, so SPY sat right on the line at 15:51; the rule keeps raw closes, as every check so far.)
  Streak = 1. If Wed also closes above its 200-day, the Thu pre-market writes CRASH GUARD OFF and the 3 slots are
  refilled at 09:52 Thu. Fix: the streak now comes from official closes at the next pre-market (README), not the 15:33 estimate.
- 09:53 check: all three open (ERAS 13.51, ECO 83.65, RXO 28.59; stops 11.84 / 69.59 / 22.72). Nothing planned to buy:
  crash guard on (streak 1), crypto out. SPY 731.27 vs today's 200-day 732.55 (below for now).
- 13:48 RXO: "RXO Q3 Earnings & Revenues Beat Estimates on Brokerage Strength" (Yahoo/Zacks recap). Good news, no
  action (rule); RXO 28.70 at 14:17, flat. Intraday checks 10:17-14:17: all three open, far from their stops.
- 15:33 Wed 11-18 summary: account $4711.06 (-288.94 vs $5,000; today -35.77): positions $2083.85 + cash $2627.21. ERAS -8.2%, ECO -5.3%, RXO +1.0% since entry; all far from stops.
  SPY 728.57 vs 200-day 732.54 → below. Crash guard already active (sells once): no further sale at 15:51. If SPY closes below today the streak resets to 0 at the Thu pre-market. Benchmark (6.6040 SPY) $4811.44 (-188.56): account behind by $100.38.

## Thu 2026-11-19

- Overnight: the machine restarted ~19:25 Wed; watcher restarted. Runs ending 03:09, 05:05, 07:00 quiet. Logged, not
  material: RXO "fully valued?" article (02:11), ERAS "fair value edges higher" analyst piece (06:10).
- 08:45 pre-market: all three open (Wed closes ERAS 13.76 vs stop 11.84, ECO 82.78 vs 69.59, RXO 28.60 vs 22.72).
  Pre-market: ERAS 13.85 (+0.7%), ECO 83.60 (+1.0%), RXO no trades yet, SPY 737.62 (+1.0%). News (24 h): only the two
  opinion pieces above and Wed's RXO earnings recap. No deal, halt or legal news → hold all. Watch: NVDA 152.82 (+1.2%);
  TTWO 210.45 (-2.8%) on GTA VI launch day; background only (no setup trades under v3). Crypto: BTC 62,987 < 50-day
  78,578, ETH 1,775 < 2,325 → stay out.
- Crash guard: SPY's official Wed close 730.20 < its 200-day 732.55 → streak reset to 0 (was 1). Guard stays on; the 3
  slots stay in cash. SPY needs 2 closes in a row above its 200-day before the refill. No other empty slot → no buys planned.
- 09:53 check: all three open (ERAS 14.03, ECO 83.55, RXO 28.71; stops 11.84 / 69.59 / 22.72). Nothing planned to buy:
  crash guard on (streak 0), crypto out. SPY 737.71 (+1.0%), above its 200-day for now; only the official close counts.
- Intraday checks 10:18-13:47: all three open, far from their stops. Watcher runs ending 10:52, 12:47 quiet.
- 13:58 ECO watcher event: "Is ECO a Buy Now as Soaring Earnings Offset Debt and Dilution Risks?" (Yahoo opinion piece,
  12:52). It matched "soar"/"dilut"; no share offering or other deal, halt or legal news in 72 h of ECO headlines.
  No action (rule). ECO 81.92 (-1.0% today) vs stop 69.59. Watcher restarted.
- Intraday checks 14:18-15:17: all three open, far from their stops.
- 15:34 Thu 11-19 summary: account $4754.42 (-245.58 vs $5,000; today +33.37): positions $2127.21 + cash $2627.21. ERAS -3.5%, ECO -4.4%, RXO +1.2% since entry; all far from stops.
  SPY 716.61 vs 200-day 732.70 → below (big reversal: opened 739.31, +1.3%, now -1.9%; QQQ -2.1%). Crash guard already active (sells once): no further sale at 15:51. Streak stays 0 if it closes below. Benchmark (6.6040 SPY) $4732.49 (-267.51): account AHEAD by $21.93 (was behind by $100.38 on Wed).
- Overnight Thu→Fri: machine restarted ~20:05 Thu; watcher restarted. Runs ending 15:54, 17:49, 19:45, 22:01, 23:56,
  01:51 quiet. 00:03 ECO: "Okeanis Eco Tankers Corp. – Ex Dividend Date" (Yahoo). Not a sell event, but it changes the
  scorekeeping: on the ex-date the price drops by the dividend while a holder is owed the cash. Amount and date not
  confirmed: the article site is blocked from this machine and Yahoo's quote API needs a login token. ECO's recent
  dividends (Yahoo chart data): $1.55 (03-02), $2.00 (05-27), $5.25 (08-13). Fix: from now on the pre-market check reads
  dividend events for every holding and credits qty x amount to cash on the ex-date (README step 3). SPY's next
  ex-date is mid-December (last ones 09-18, 06-18, 03-20), after 12-11, so the benchmark needs no adjustment.
- 07:05 ERAS watcher event: "Erasca Reports Broad and Robust Phase 1 Clinical Efficacy and Favorable Safety Data for
  Pan-RAS Molecular Glue ERAS-0015" (company release, 07:00). First pre-market trade after it: 12.50 (-12.1% vs Thu
  close 14.22; thin pre-market, one 5-minute bar), so the market is reading it as "sell the news" for now. Rule: trial
  data → no discretionary sale; the -20% stop (11.84, 5.3% below 12.50) handles the risk, and a gap below it at the
  open fills at the open. ERAS -15.6% since entry at 12.50. Watcher restarted.

## Fri 2026-11-20

- 08:45 pre-market: all three open (Thu closes ERAS 14.22 vs stop 11.84, ECO 83.02 vs 69.59, RXO 28.60 vs 22.72).
  Pre-market: ERAS 13.25 (-6.8%; was 12.50 at 07:05), ECO 82.48 (-0.7%), RXO 28.62 (+0.1%), SPY 708.52 (-1.0%).
  News (24 h): ERAS Phase 1 data for ERAS-0015 (07:00 release; 07:38 "44% response rate in advanced pancreatic
  cancer"; 08:16 "Erasca falls 5% as early RAS cancer data leave key questions unanswered"), ECO ex-dividend notice
  (see overnight). No deal, halt or legal news → hold all (trial data: no discretionary sale; the stop handles it).
  Dividends: no new event in Yahoo's data for ERAS, ECO or RXO yet; ECO's -0.7% pre-market does not look like a large
  ex-dividend drop, so the ex-date is probably later. Checked again each pre-market. Watch: NVDA 141.04 (-3.4%), TTWO
  212.20 (+1.7%): background only. Crypto: BTC 61,902 < 50-day 78,145, ETH 1,755 < 2,307 → stay out.
- Crash guard: SPY's official Thu close 715.87 < its 200-day 732.69 → streak stays 0. Guard on; 3 slots in cash.
- 09:52 check: all three open (ERAS 13.79, opened 13.13 = its low so far; ECO 85.39; RXO 28.54; stops 11.84 / 69.59 /
  22.72). Nothing planned to buy: crash guard on (streak 0), crypto out. SPY 713.92 (-0.3%).
- Intraday checks 10:17-15:18: all three open, far from their stops. 12:30 and 13:05 ERAS commentary pieces (BioPharma
  Dive; "Erasca Throws Down A Gauntlet"): industry comparison with Revolution Medicines, no action.
- 15:34 Fri 11-20 summary: account $4731.57 (-268.43 vs $5,000; today -14.40): positions $2104.36 + cash $2627.21. ERAS -7.5%, ECO -2.1%, RXO -0.1% since entry; all far from stops.
  SPY 690.29 (-3.6% today; QQQ -5.5%, VIX 35.5) vs 200-day 732.76 → below, 5.8% under. Crash guard already active (sells once): no further sale at 15:51. Benchmark (6.6040 SPY) $4558.70 (-441.30): account AHEAD by $172.87. The 53% cash from the guard is what is holding up.
- 15:52 close check: all three open (ERAS 13.67, ECO 85.30, RXO 28.39). No guard sale (already active).

### Weekly report 1 (Thu 11-12 to Fri 11-20, at the Fri close)

- Account $4721.11 (-$278.89, -5.6%): cash $2627.21 + ERAS 50 x 13.61, ECO 8 x 84.83, RXO 26 x 28.26.
  Realized -$197.97 (JNJ day trade -29.51 on 11-12; crash-guard sales 11-17: MRNA -73.32, AMD -46.54, VSXY -48.60);
  open positions -$80.92.
- SPY benchmark: 690.87 close (-8.75% since 757.12 on 11-12) → $4562.51 (-$437.49). Account AHEAD by $158.60.
- Holdings since entry 11-13: ERAS -8.1%, ECO -2.5%, RXO -0.5%. Stops hit: none of the -20% stops (JNJ's day-trade
  stop on 11-12 was the only stop all week). Crash guard on since 11-17; SPY 5.7% under its 200-day (732.76).
- Lesson: in a falling market the crash guard's cash did the work (the 3 sold names are lower now); we lost less than
  SPY but still lost money, and one week is too short to call the strategy good or bad.

- Sat 11-21 correction: SPY's official Fri close is 689.81 (the report used 690.87, a 15:52 price). Benchmark $4555.51 (-8.89%); account $4721.11, so ahead by $165.60 (not $158.60).

## Mon 2026-11-23

- Weekend: news watcher quiet Fri 16:43 to Mon 08:18 (container restart Sat 23:37, watcher restarted). S&P futures reopened Sun 18:00 ET about +2% (7078 vs Fri 6935); reason not found in the headlines.
- 08:46 pre-market: stops all OPEN (ERAS 11.84, ECO 69.59, RXO 22.72). Pre-market ERAS 14.00 (+2.9%), ECO 78.70 (-7.2%), RXO no trades yet; SPY 706.46 (+2.4%); NVDA 136.53 (+8.8% after -14% Fri); TTWO 218.42.
- Crash guard: SPY's official Fri close 689.81 vs 200-day 732.76, below; streak stays 0, guard active.
- ECO dividend $7.00/share (Yahoo dates the ex-date 11-20; the NYSE price drop is showing today, likely the Oslo vs US ex-date difference, not confirmed). Held since 11-13, so credited 8 x 7.00 = $56.00: cash $2627.21 -> $2683.21. ECO's -7% pre-market is mostly this payout, not a loss.
- Crypto: BTC 61,202 vs 50-day 76,664; ETH 1,723 vs 2,246; both below, stay out.
- News on holdings: nothing new since Fri 13:05 (ERAS trial articles). No refills (guard active).
- 09:53: stops all OPEN (ERAS 14.01, ECO 80.17, RXO 28.47). No planned entries (guard active, crypto below 50-day). SPY 717.32 (+4.0%). Account $4765.29 vs SPY benchmark $4737.18 (ahead $28.11; the cash lags a rally).
- 12:10 **CRASH GUARD OFF by the owner** ("Gang do whatever you want the guard is off"), after SPY +4.8% and NVDA +32% (board reinstated Jensen Huang as CEO). Account had fallen $19.65 behind the SPY benchmark because of the guard's cash. Owner's call overrides the 2-day rule; the -20% stops stay.
- 12:14 **Refill 3 slots** from a fresh momentum_pick.py (1341 stocks, 22 pass; slot = (cash 2683.21 - 500) / 3 = $727.74):
  SLS 53 @ 13.73 (SELLAS, biotech, #1, 12-1 mom +647%, stop 10.98), VSXY 7 @ 94.68 (Victoria's Secret, retail, #6, +154%, stop 75.74),
  SN 3 @ 223.63 (SharkNinja, appliances, #8, +128%, stop 178.90). Skipped: FOSL, ETON, EVC (under $50M a day), ORKA (third biotech), RXO (held).
  News: SLS won its Phase 3 AML trial (11-17), then sold $150M of new shares (closed 11-20); ATR 18.9%, so it can swing 20% in a day. VSXY: Moody's outlook to positive (11-20), results due early Dec. SN: nothing material. Cash left $621.87.
- 12:15 watcher EVENT (first read of the new holdings' feeds): 29 older SLS/VSXY/SN headlines, all seen in the pre-buy news check (SLS trial win and $150M offering, VSXY Moody's/upgrade, SN Q3 beat). No deal, halt or legal news → hold. Watcher restarted.
- 15:33 summary: account $4737.07 (-$262.93 vs $5,000, -5.3%): cash $621.87 + ERAS 13.94 (-5.9%), ECO 78.99 (-9.2%; -1.1% with the $56 dividend), RXO 28.59 (+0.7%), SLS 13.16 (-4.1%), VSXY 95.59 (+1.0%), SN 225.34 (+0.8%). All stops OPEN.
  SPY 723.98 (+5.0%) → benchmark $4781.16 (-4.4%); account behind by $44.09. SPY vs live 200-day 732.92: below (info only, guard off).
- 19:25 NEWS EVENT (logged after a container restart): SharkNinja (SN) will join the S&P 500 (AES leaves), per 4 headlines 18:15-19:21. Good news, not a sell rule. SN closed 225.37 (entry 223.63), after hours 227.05. Hold.

## Tue 2026-11-24
- Mon official closes: SPY 722.29 (my 15:33 line used 723.98, a 15:33 price). Account at Mon close $4729.69 (-5.4%) vs SPY benchmark $4770.00 (-4.6%): behind $40.31.
- 08:45 PRE-MARKET: all 6 stops OPEN. Pre-market: ERAS 13.90 (+0.1%), ECO 80.03 (+1.7%), RXO no trades, SLS 13.25 (-0.2%), VSXY no trades, SN 223.90 (-0.7% after +6.0% Mon on the S&P 500 news). SPY 713.47 (-1.2%), NVDA 156.98 (-4.9%).
  News: SN joins the S&P 500 (AES leaves); VSXY board chair succession and Amazon pulling unauthorized VS listings on Thanksgiving (minor); ERAS December conference talks (routine). One SN headline is about Smith+Nephew, a ticker mix-up: ignored. No sell rule hit.
  Dividends: none new (ECO's 11-20 $7.00 already credited). Crypto: BTC 60078 < 50d 76159, ETH 1693 < 50d 2226: stay out. No empty slots: no refill. Crash guard off (SPY below its 200-day 732.91, info only).
- 09:53 ENTRIES: none planned (no empty slots, crypto out). All 6 stops OPEN. Account $4766.89 (-4.7%) vs SPY 719.10 benchmark $4748.94: ahead $17.95.
- 11:10 NEWS WATCHER EVENT: ERAS +10.2% today, 15.30 (entry 14.81). No new headline explains it (only the 08:01 conference notice). Up move, no sell rule: hold.
- 13:37 NEWS WATCHER EVENT: VSXY chair Donna James steps down, Rod Little new chair (WWD). Same succession already announced 07:00 and logged pre-market; VSXY 95.66 (entry 94.68). Not a sell rule: hold.
- 15:33 DAILY SUMMARY: all 6 stops OPEN. ERAS 15.65 (+5.6%), ECO 80.26 (-7.7% price, +0.3% with the $56 dividend), RXO 28.80 (+1.4%), SLS 13.09 (-4.7%), VSXY 92.08 (-2.8%), SN 229.30 (+2.5%). Cash 621.87. Account $4820.80 (-3.6%).
  SPY 716.13 → benchmark $4729.32 (-5.4%); account AHEAD by $91.48. SPY vs live 200-day 733.02: below (info only, guard off).

## Wed 2026-11-25
- Tue official closes: SPY 718.78. Account at Tue close $4848.63 (-3.0%) vs SPY benchmark $4746.82 (-5.1%): AHEAD $101.81.
- 08:45 PRE-MARKET: all 6 stops OPEN. Pre-market: ERAS 15.50 (-2.1%), ECO 79.00 (-1.5%), RXO no trades, SLS 12.86 (-2.9%), VSXY 92.30 (-1.2%), SN 226.60 (-1.0%). SPY 703.60 (-2.1%), NVDA 145.89 (-6.1%).
  Market: the AI-stock selloff is back (Nasdaq futures down), PCE inflation came in hotter than expected (Fed worries), and reports say a new round of Trump tariffs is close. None of our 6 is an AI/chip stock.
  News on holdings: only more SN S&P 500 coverage, an ERAS hype piece (no new facts) and an Abercrombie earnings item tagged to VSXY (a peer, not VSXY). No sell rule hit.
  Dividends: none new. Crypto: BTC 58167 < 50d 75638, ETH 1631 < 50d 2205: stay out. No empty slots: no refill. Thu 11-26 market closed (Thanksgiving); Fri 11-27 closes 13:00.
- 09:41 NEWS WATCHER EVENT: SLS -8.9% today, 12.07 (entry 13.73, stop 10.98, 9% below). No SLS news in 48h; the whole market is falling (SPY 698.02, -2.9%). No sell rule hit: hold, the -20% stop stays.
- 09:52 ENTRIES: none planned (no empty slots, crypto out). All 6 stops OPEN. Account $4694.25 (-6.1%) vs SPY 697.71 benchmark $4607.68: ahead $86.58.
- 15:33 DAILY SUMMARY: all 6 stops OPEN. ERAS 15.77 (+6.5%), ECO 81.60 (-6.2% price, +1.9% with the $56 dividend), RXO 29.27 (+3.0%), SLS 12.76 (-7.1%), VSXY 90.45 (-4.5%), SN 232.55 (+4.0%). Cash 621.87. Account $4831.15 (-3.4%).
  SPY 714.74 → benchmark $4720.14 (-5.6%); account AHEAD by $111.00. SPY vs live 200-day 733.15: below (info only, guard off). Market recovered most of the morning drop (SPY was 697.71 at 09:52).

## Thu 2026-11-26 (market CLOSED, Thanksgiving)

- 08:34 NEWS EVENT: ERAS "Is Erasca Reasonable After Its ERAS 0015 Trial Progress?" is a valuation opinion piece, not new trial data or a filing. Not a sell trigger. Market closed. Hold.

- 08:44 PRE-MARKET: market CLOSED (Thanksgiving). Step 0 only: news watcher running. No trades. Fri 11-27 closes early at 13:00.

## Fri 2026-11-27 (early close 13:00 ET)

- Wed official closes: ERAS 15.82, ECO 81.59, RXO 29.30, SLS 12.77, VSXY 91.54, SN 232.50; SPY 716.70 (my Wed 15:33 line used intraday 714.74). Account $4842.48 (-3.2%) vs bench $4733.09 (-5.3%), AHEAD $109.39.
- 08:45 PRE-MARKET: watcher running; all 6 stops OPEN (nearest: SLS 12.77 vs stop 10.98, 14% room). Holdings news since Wed: only opinion/preview pieces (ERAS valuation piece, VSXY earnings preview: VSXY reports next week, so expect a bigger move). No Friday pre-market prints yet. S&P futures 7307.75 at 08:35, about +0.8% above Wed evening (headline: "futures top 7,300"). Crypto: BTC 61,355 vs 50d 74,679, ETH 1,720 vs 50d 2,167, both BELOW, stay out. No empty slot (6/6 held, cash $621.87), so no refill plan. Short day: close 13:00, so the 15:33/15:51 checks run after the close.
- 09:53 ENTRIES: none planned (6/6 held). All stops OPEN. ERAS 16.88 (+6.7% today), SLS 12.59, ECO 80.60. Account $4873.85 vs bench $4766.24 (SPY 721.72), AHEAD $107.61.
- 14:20 NEWS EVENT (after the 13:00 close): ERAS headline "Erasca Reports Early Cancer Responses, Speeds Up Phase 3 Pancreatic Trial Plan" (MarketBeat). Could not open the story (site not on this environment's network allowlist), so I could not confirm whether it is new or a recap of earlier news. The headline is positive and matches none of the sell rules (buyout, halt, fraud, bankruptcy, delisting). Hold. ERAS rose about 6% today.
- 15:34 DAILY SUMMARY (closes final at 13:00): all 6 stops OPEN. ERAS 16.86 (+13.8%), ECO 81.12 (+1.3% with the dividend), RXO 29.47 (+3.8%), SLS 13.66 (-0.5%), VSXY 94.23 (-0.5%), SN 236.98 (+6.0%). Cash 621.87. Account $4974.58 (-0.5%).
  SPY 728.32 (+1.6% today) → benchmark $4809.83 (-3.8%); account AHEAD by $164.75. SPY vs live 200-day 733.34: below (info only, guard off). Account +$132.10 today (vs Wed close $4842.48).

### Weekly report 2 (Mon 11-23 to Fri 11-27, closes final at the 13:00 early close)

- Account $4974.58 (-$25.42, -0.5% vs $5,000): cash $621.87 + ERAS 50 x 16.86, ECO 8 x 81.12, RXO 26 x 29.47, SLS 53 x 13.66, VSXY 7 x 94.23, SN 3 x 236.98.
- SPY benchmark: 728.32 (-3.8% since 757.12 on 11-12) → $4809.83. Account AHEAD by $164.75 (it was ahead $165.60 at last week's close).
- This week: account +$253.47 (+5.4%, includes the $56 ECO dividend) vs SPY +$254.32 (+5.6%). A tie: SPY beat us by $0.85.
- Holdings since entry: ERAS +13.8%, SN +6.0%, RXO +3.8%, ECO +1.3% (with the dividend), SLS -0.5%, VSXY -0.5%. Stops hit: none.
- Moves: Mon 11-23 the owner turned the crash guard off; 3 empty slots refilled at 12:14 (SLS, VSXY, SN). No sales.
- Lesson: our whole lead over SPY still comes from week 1 (losing less while the market fell); this week our picks only matched the market. Two weeks is too short to call the stock picking good.

### After the close (Fri 11-27)
- 18:14 ET NEWS SLS: Yahoo headline "SELLAS (SLS) Cleared A Phase 3 Hurdle, Is It Still Below Fair Value?" (a valuation/opinion piece; the article could not be read, the proxy blocks finance.yahoo.com, so its details are unverified). Not a sell trigger (no buyout, halt, fraud, bankruptcy or delisting). HOLD SLS 53, stop 10.98 unchanged.

## Mon 2026-11-30
- 01:05 ET NEWS SLS: Stocktwits headline "SLS Stock Tracks Best Month Since June After Leukemia Vaccine Win, Sellas CEO To Ring Nasdaq Bell Amid Buyout Buzz". 'Buyout buzz' is a RUMOR, not an agreed deal, so it is not a sell trigger. Article not readable (proxy blocks stocktwits.com); unverified. HOLD SLS 53, stop 10.98 unchanged.
- 08:45 PRE-MARKET: watcher running; all 6 stops OPEN (nearest: ECO 81.12 vs stop 69.59, 14% room). Holdings news since Fri: ECO valuation opinion piece (not material); SLS 'buyout buzz' headline at 01:05 (rumor, logged above, hold). Pre-market prints: SLS 14.15 (+3.6% vs Fri 13.66), ERAS 17.00 (+0.8%), ECO 81.86 (+0.9%), SN 237.00 (flat); RXO and VSXY no trades yet. SPY pre-market 730.37 vs Fri 728.32 (+0.3%). Dividends: only ECO $7.00 ex 11-20, already credited ($56). Crypto: BTC 59,164 vs 50d 72,828, ETH 1,645 vs 50d 2,099, both BELOW, stay out. No empty slot (6/6 held, cash $621.87), so no refill plan. VSXY earnings due this week (per the 11-27 preview; date not re-checked).
- 09:53 ENTRIES: none planned (6/6 held). All stops OPEN. Live: ERAS 17.32 (+2.7% today), ECO 80.97, RXO 29.34, SLS 14.58 (+6.7%), VSXY 100.25 (+6.4%), SN 236.46. Account $5081.94 (+1.6% vs $5,000) vs bench $4833.53 (SPY 731.91, +0.5% today); AHEAD $248.41.
- 10:27 MOVE VSXY: +8.2% today (101.95 vs Fri 94.23; +7.7% since our 94.68 buy). No headline found in the last 72h, so the cause is unknown (earnings due this week per the 11-27 preview). Not a sell trigger: HOLD VSXY 7, stop 75.74.
- 15:33 DAILY SUMMARY: all stops OPEN. ERAS 17.07 (+15.2%), ECO 83.50 (+4.0% with the dividend), RXO 29.09 (+2.4%), SLS 14.36 (+4.6%), VSXY 103.56 (+9.4%), SN 236.09 (+5.6%). Account $5093.52 (+1.9% vs $5,000), +$118.94 today (vs Fri close $4974.58).
- SPY 734.12 (+0.8% today), bench $4848.16 (-3.0%); AHEAD $245.36. SPY 200d 733.61: back ABOVE (info only).
- Mon official close: ERAS 17.26, ECO 83.38, RXO 29.15, SLS 14.56, VSXY 103.08, SN 235.70 -> account $5110.15; SPY 732.92 -> bench $4840.20; AHEAD $269.95.

## Tue 2026-12-01

- 08:45 PRE-MARKET: watcher running (quiet overnight, no new headlines on holdings). Stops all OPEN; nearest ECO 16.5% room. Pre: ERAS 17.46, ECO 84.50, RXO 29.11, SLS 14.82, SN 234.99, VSXY no trades; SPY pre 735.57. News: SN 08:30 product launch (Shark Jet), not material, HOLD. BTC 60,655 / ETH 1,703 still below 50d (72,414 / 2,085): crypto stays out. No empty slot, no refill. VSXY earnings: 'next week' per the 11-26 headline; exact date NOT verified (Nasdaq/Yahoo date lookups returned nothing). Hold through it per rules.
- 09:53 ENTRIES: none planned, none made. Stops all OPEN. Account $5180.61 vs bench $4868.47 (SPY 737.20), AHEAD $312.14. SLS 15.75 (+8.2% today).
- 09:56 MOVE SLS: +9.1% (15.89), no new headline in 24h (Nov 30 'buyout buzz' still unverified rumor). HOLD per rules.
- 12:12 NEWS SN: 'Jim Cramer's SharkNinja pick faces a holiday test after tariff refunds' (opinion piece, no company event). HOLD.
- 15:33 DAILY SUMMARY: all stops OPEN. ERAS 17.66 (+19.2%), ECO 84.20 (+4.8% with the dividend), RXO 29.47 (+3.8%), SLS 16.74 (+21.9%), VSXY 100.77 (+6.4%), SN 237.38 (+6.2%). Account $5249.24 (+5.0% vs $5,000), +$139.09 today (vs Mon close $5110.15).
- SPY 739.41 (+0.9% today), bench $4883.06 (-2.3%); AHEAD $366.18. SPY 200d 733.89: above (info only).
- 15:52 CLOSE: all stops OPEN, nothing sold.

### After the close (Tue 12-01)

- 20:28 / 21:14 ET NEWS SLS: 'Stock looks pricey after a very large run up' (valuation opinion) and 'Climbs 14% ahead of a big moment' (recap; article not opened). No deal, halt, fraud or bankruptcy. HOLD. (Container restarted 21:15; watcher restarted.)
- Tue official close: ERAS 17.63, ECO 84.88, RXO 29.38, SLS 16.65, VSXY 99.06, SN 240.42 -> account $5243.42 (+$133.27 vs Mon close); SPY 739.05 -> bench $4880.69; AHEAD $362.73.

## Wed 2026-12-02

- 08:45 PRE-MARKET: watcher running, quiet overnight (no new headlines after Tue 21:14). Stops all OPEN; nearest ECO 18.0% above its stop. Pre: ERAS 17.63 (no trades), ECO 82.92, RXO no trades, SLS 16.20, VSXY 100.10, SN 241.45; SPY pre 740.88. BTC 59,825 / ETH 1,678 still below their 50d (71,928 / 2,068): crypto stays out. No empty slot, nothing to buy. VSXY earnings expected this week (11-26 headline said 'next week'); exact date still NOT verified. Hold through it.
- 09:30 FALSE ALARM SLS: watcher said +14.4%, but at 09:30 sharp Yahoo still compared Tue's close (16.65) with Mon's (14.56). Real move: 16.34, -1.9% vs Tue. FIX: watcher now checks moves from 09:35, and the bad alert was cleared so a real SLS 8% move today still alerts.
- 09:17 NEWS SN: Trefis 'Why is everybody paying a premium for SharkNinja stock?' (valuation opinion). HOLD.
- 09:53 ENTRIES: none planned (no empty slot, crypto below 50d). Stops all OPEN. ERAS 17.47, ECO 83.12, RXO 29.43, SLS 16.80, VSXY 99.56, SN 247.22. Account $5254.87 (+$11.45 today) vs bench $4887.88 (SPY 740.14); AHEAD $366.99.
- 12:53 NEWS ECO: '3 reasons why growth investors shouldn't overlook Okeanis Eco Tankers' (promo/opinion). HOLD.
- 13:06 REPORT (owner asked): account $5225.19 (-$18.23 today) vs bench $4890.69 (SPY 740.57); AHEAD $334.50. SN 252.13 (+4.9% today), VSXY 94.53 (-4.6%), SLS 16.01 (-3.8%).
- 15:33 DAILY SUMMARY: ERAS 18.48 (+24.8%), ECO 83.67 (+4.2% with div), RXO 29.38 (+3.4%), SLS 16.52 (+20.3%), VSXY 97.44 (+2.9%), SN 254.40 (+13.8%). Account $5300.11 (+6.0%), +$56.69 today (vs Tue close $5243.42).
  SPY 740.16 (+0.2% today), bench $4888.02 (-2.2%); AHEAD $412.09. SPY 200d 734.17: above (info only).
- 15:52 CLOSE: all stops OPEN, nothing sold.

## Thu 2026-12-03

- 06:31 NEWS SN: 'SharkNinja stock looks fairly priced following S&P 500 entry' (valuation opinion). HOLD. (Container restarted Wed 19:22; watcher restarted.)
- Wed official close: ERAS 18.37, ECO 83.70, RXO 29.27, SLS 16.67, VSXY 96.63, SN 256.05 -> account $5299.06 (+$55.64 vs Tue close); SPY 738.86 -> bench $4879.43; AHEAD $419.63.
- 07:30 NEWS VSXY EARNINGS (Q3, press release via Yahoo RSS summary): net sales +11% to $1.637B, above guidance; adjusted operating income $18M near the high end; full-year sales guidance RAISED. Also winding down the Adore Me brand. AP snapshot says a net loss (figure cut off). Articles blocked (403), so WHY the stock fell is NOT verified. Pre-market: 96.63 -> 77.8 at 07:30, low 75.00 at 07:45, now ~78.50 (-18.8%). Stop 75.74 (-20% from 94.68). Rule: earnings is not a sell reason -> HOLD; the -20% stop decides on regular-hours bars (a gap below 75.74 fills at the open).
- 08:08 NEWS SN: Trefis 'What is driving SharkNinja stock higher?' (opinion). HOLD.
- 08:45 PRE-MARKET: watcher running. Stops OPEN on Wed closes; VSXY only 3.5% above its stop pre-market. Pre: ERAS 18.70, ECO 82.95, RXO no trades, SLS 16.21, VSXY 78.50, SN 253.00; SPY pre 732.90 (below 200d 734.17, info only). BTC 52,234 / ETH 1,546 far below 50d (71,322 / 2,050), 'Bitcoin dives' headline: crypto stays out. No empty slot yet; if VSXY stops, refill at the 09:52 check from a fresh momentum_pick.py.
- 09:00 NEWS VSXY: 'Reports break-even earnings for Q3' (Zacks/AP recap of the same report). HOLD.
- 09:35 MOVE VSXY: -19.6% (opened 78.50, low 77.11, last 77.95). Stop 75.74 NOT hit (regular-hours bars). HOLD; the stop stays live.
- 09:43 STOP VSXY: the 09:36 bar fell to 75.00 (below 75.74). SOLD 7 @ 75.74 (stop price) = $530.18. Loss -$132.58 (-20.0%) vs entry 94.68. Cash $1152.05. (Real money could have filled lower: it traded down to 74.22 by 09:41.) Slot empty -> refill at the 09:52 check from a fresh momentum_pick.py.
- 09:43 NEWS ERAS: 'How investors are reacting to Erasca early cancer trial results' (recap of the 11-27 data). HOLD.
- 09:47 REFILL PLAN: fresh momentum_pick.py (1336 stocks, 57 pass). Biotech cap full (ERAS, SLS), so MRNA/CLYM/ORKA/ETON/ABSI/RLAY skipped; OPTX/ABCL/IRDM under $50M a day. Pick = OKTA (security software, new industry, $821M a day). News: Q3 beat Tue, fell on outlook Wed, +13% today with cybersecurity stocks; no deal, halt or legal issue. Caveat: buying after a +13% day (rules have no gap filter for momentum refills). Slot = cash 1152.05 - 500 = $652 -> 2 shares at the 09:52 check.
- 09:53 BUY OKTA: 2 @ 233.02 (live, +10.8% today) = $466.04. Stop 186.41 (-20%). Cash $686.01. Stops on the other 5 all OPEN.
- 09:53 WATCHER OKTA (new ticker, so it replayed known items): 'Looks fully valued' (valuation opinion) and the Q3 call transcript, both from before the buy; move +10.9% = the same jump we bought into. HOLD.
- 11:03 NEWS OKTA: 'Can enterprise adoption and AI security extend its growth runway?' (opinion). HOLD.
- 13:07 MOVE SLS: +8.4% (18.07), no new headline. HOLD.
- 15:33 DAILY SUMMARY: ERAS 18.73 (+26.5%), ECO 79.63 (-0.4% with div), RXO 29.59 (+4.2%), SLS 17.86 (+30.1%), SN 258.40 (+15.5%), OKTA 234.61 (+0.7%); cash $686.01. Account $5219.76 (+4.4%), -$79.30 today (vs Wed close $5299.06; VSXY stop cost -$132.58 realized).
  SPY 738.71 (0.0% today), bench $4878.41 (-2.4%); AHEAD $341.35. SPY 200d 734.43: above (info only).
- 15:51 CLOSE: all 6 stops OPEN, nothing sold.

## Fri 2026-12-04

- 08:44 PRE-MARKET: watcher running; all 6 stops OPEN. Thu official closes: ERAS 18.71, ECO 79.99, RXO 29.61, SLS 17.66,
  SN 257.99, OKTA 232.17, SPY 739.18 (200-day 734.43, above). Account at the Thu close $5205.58 (+4.1%) vs bench $4881.54
  (6.6040 x 739.18): AHEAD $324.04 (15:33 estimate was $5219.76). Pre-market: ERAS 18.65, ECO 80.23, SLS 17.79, SN 259.38,
  OKTA 233.00, SPY 737.21; RXO no pre-market quote. News (16h): SLS headline that 3 directors disclosed planned share sales
  (not a sell trigger: hold); OKTA post-earnings and opinion pieces, plus macro (tech futures weak on OpenAI news): hold.
  Nothing material (no deal, halt, fraud, bankruptcy). Dividends: only ECO $7.00 (already credited), none new.
  Crypto: BTC 52430 < 50-day 70738, ETH 1588 < 50-day 2034: stay out. No empty slots, no refill.
- 09:52 ENTRIES: watcher running; all 6 stops OPEN (ERAS 19.00, ECO 80.29, RXO 29.63, SLS 17.72, SN 261.00,
  OKTA 234.97). Nothing planned, nothing bought.
- 12:01 NEWS: OKTA "surged as AI agent proliferation fuels identity security demand" (recap/opinion piece) and SN
  "up 18.8% since last earnings" (recap): no deal, halt, fraud or bankruptcy: HOLD both.
- 14:41 news feed: OKTA opinion piece (Barchart, "still undervalued?"): hold.
- 15:33 DAILY SUMMARY: all 6 stops OPEN. ERAS 19.16, ECO 80.00, RXO 29.64, SLS 18.27, SN 262.79, OKTA 230.56. Account $5272.32
  (+5.45%), +$66.74 today. SPY 727.12 (-1.6% today): bench $4801.89; AHEAD $470.43. SPY below its 200-day (734.64), info only (guard off).
- 15:51 CLOSE: all 6 stops OPEN, nothing sold.

### Weekly report 3 (Mon 11-30 to Fri 12-04, at the Fri close)

- Account $5254.00 (+$254.00, +5.1% vs $5,000): cash $686.01 + ERAS 50 x 19.10, ECO 8 x 80.22, RXO 26 x 29.54, SLS 53 x 18.08, SN 3 x 262.71, OKTA 2 x 228.41.
- SPY benchmark: 728.08 (-3.8% since 757.12 on 11-12) → $4808.24. Account AHEAD by $445.76 (it was ahead $164.75 at last week's close).
- This week: account +$279.42 (+5.6%) vs SPY -$1.59 (0.0%). We won the week by $281.
- Holdings since entry: SLS +31.7%, ERAS +29.0%, SN +17.5%, RXO +4.0%, ECO +0.3% (with the dividend), OKTA -2.0%.
  Stops hit: VSXY Thu 12-03 at 75.74 (-$132.58, gapped down after earnings). Refill: OKTA 2 @ 233.02 (12-03 09:53).
- This week by stock: SLS +$234, ERAS +$112, SN +$77, RXO +$2, ECO -$7, OKTA -$9, VSXY -$129.
- Lesson: two small, jumpy biotechs (SLS, ERAS) made $346, more than the whole week's gain; the lead is concentrated, not proven skill. One week left.
- 20:26 NEWS (after hours): OKTA, Yahoo piece "fair value lift as analysts split on AI outlook". Opinion/recap, not a buyout, halt, fraud or bankruptcy. HOLD.
- Sun 12-06 23:16 NEWS: SLS, Stocktwits/Yahoo RSS "extends 6-day rally overnight; traders await ASH leukemia trial update; CEO addresses insider sales". Not a buyout, halt, fraud or bankruptcy. HOLD. Risk noted: a trial update at ASH can swing a small biotech hard either way; the -20% stop (10.98) stays.

## Mon 2026-12-07

- 08:44 PRE-MARKET: watcher running (restarted after a container restart at 03:39). All 6 stops OPEN (nearest: OKTA 228.41 vs stop 186.41, 18% room). Fri closes: ERAS 19.10, ECO 80.22, RXO 29.54, SLS 18.08, SN 262.71, OKTA 228.41, SPY 728.08. Account at the Fri close $5254.00 (+5.1%) vs bench $4808.24; AHEAD $445.76. Pre-market: ERAS 18.61 (-2.6%), ECO 81.50 (+1.6%), RXO 29.50, SLS 18.20 (+0.7%), SN 264.00 (+0.5%), OKTA 228.49 (flat), SPY 724.80 (-0.5%). Weekend news: OKTA analyst-split piece (Fri 20:10) and Trefis opinion piece (07:34); SLS 'awaits ASH leukemia update, CEO addresses insider sales' (Sun 23:11) and 'to present at the J.P. Morgan Healthcare Conference' (08:35). None is a buyout, halt, fraud or bankruptcy: HOLD all. Dividends: none new (ECO's 11-20 $7.00 already credited). Crypto: BTC 46,694 vs 50d 68,421, ETH 1,455 vs 50d 1,970, both BELOW: stay out. No empty slot (6/6 held, cash $686.01): no refill. SPY below its 200-day (734.65), info only (guard off). Last week of the month: everything is sold at the Fri 12-11 close.
- 09:53 ENTRIES: none planned (no empty slot, crypto below 50d). Watcher running. All 6 stops OPEN. ERAS 18.39, ECO 82.65, RXO 29.57, SLS 17.39, SN 266.58, OKTA 220.44. Account $5193.99 (-$60.01 today) vs bench $4772.58 (SPY 722.68); AHEAD $421.42.
- 10:53 MOVE: OKTA -8.3% (209.48 vs Fri 228.41). Sector-wide, not company news: CRWD -7.5%, ZS -7.1%, NET -4.0%, PANW -3.4%; Yahoo headline 10:28 "Cybersecurity stocks fall amid questions over encryption budget boost". No OKTA-specific item besides a Trefis opinion piece. Not a buyout, halt, fraud or bankruptcy: HOLD. Stop 186.41 is 11% below (loss at stop -$93.22 on 2 shares).
- 15:33 DAILY SUMMARY: all 6 stops OPEN. ERAS 18.53 (+25.1%), ECO 83.98 (+4.6% with the dividend), RXO 29.66 (+4.5%), SLS 17.27 (+25.8%), SN 264.20 (+18.1%), OKTA 206.47 (-11.4%). Cash 686.01. Account $5176.48 (+3.5% vs $5,000), -$77.52 today (vs Fri close $5254.00).
  Bench 6.6040 x SPY 719.95 = $4754.55; AHEAD $421.93 (Fri $445.76). SPY below its 200-day (734.80), info only (guard off).
- Tue 12-08 02:50 NEWS: SLS, Stocktwits/Yahoo RSS "climbs overnight: Sellas has reportedly settled on a leukemia vaccine price before filing for FDA approval". This is good news, but 'reportedly' means it is not confirmed by the company. It is not a buyout, halt, fraud or bankruptcy, so HOLD. The -20% stop (10.98) stays.

## Tue 2026-12-08

- 08:44 PRE-MARKET: watcher running. All 6 stops OPEN (nearest: OKTA 208.74 vs stop 186.41, 11% room). Mon closes: ERAS 18.79, ECO 84.42, RXO 29.55, SLS 17.27, SN 264.23, OKTA 208.74, SPY 721.14. Account at the Mon close $5194.65 (+3.9%), -$59.35 on Mon, vs bench $4762.41; AHEAD $432.24. Pre-market: ERAS 18.95 (+0.9%), ECO 84.77 (+0.4%), RXO no quote, SLS 17.36 (+0.5%), SN 264.00 (-0.1%), OKTA 211.58 (+1.4%), SPY 723.05 (+0.3%). Overnight news (news_feed.log + news check): SLS 'reportedly settled on a leukemia vaccine price' (02:35, not confirmed by the company, logged 02:50); OKTA 'Barndoor adopts Cross App Access on the Okta Integration Network' (07:00, small partner item) and a macro futures piece (08:05); RXO freight-sector valuation piece (Mon 16:31). None is a buyout, halt, fraud or bankruptcy: HOLD all. Dividends: none new (ECO's 11-20 $7.00 already credited). Crypto: BTC 47,672 vs 50d 67,752, ETH 1,447 vs 50d 1,951, both BELOW: stay out. No empty slot (6/6 held, cash $686.01): no refill. SPY below its 200-day (734.81), info only (guard off).
- 09:51 MOVE: OKTA +10.0% (229.62 vs Mon 208.74), now -1.5% since buy. Mostly a sector bounce that undoes Monday's drop: CRWD +6.9%, ZS +6.6%, NET +6.0%, PANW +4.9%, SPY +0.6%. Headlines: 'Why Okta is a trending stock' (Zacks, 09:06) and 'New products, agentic security and sales momentum drive the rally' (09:47), both opinion pieces. Not a buyout, halt, fraud or bankruptcy: HOLD.
- 09:52 ENTRIES: none planned (no empty slot, crypto below 50d). Watcher running. All 6 stops OPEN. ERAS 18.10, ECO 83.63, RXO 29.52, SLS 16.86, SN 261.94, OKTA 229.92. Account $5166.81 (-$27.84 today) vs bench $4792.42 (SPY 725.69); AHEAD $374.39.
- 10:48 MOVE: ERAS -8.2% (17.24 vs Mon 18.79), still +16.4% since buy. No ERAS news in the last 48h. Biotech is weak today (XBI -2.1%, IBB -0.8%, SLS -4.3%), so this looks like profit-taking after a big run (it was 19.10 on Fri). Not a buyout, halt, fraud or bankruptcy: HOLD. Stop 11.84 is 31% below.
- 15:33 DAILY SUMMARY: all 6 stops OPEN. ERAS 17.52 (+18.3%), ECO 86.70 (+7.7% with the dividend), RXO 29.42 (+3.6%), SLS 16.87 (+22.9%), SN 255.60 (+14.3%), OKTA 222.16 (-4.7%). Cash 686.01. Account $5125.63 (+2.5% vs $5,000), -$69.02 today (vs Mon close $5194.65).
  Bench 6.6040 x SPY 724.96 = $4787.64; AHEAD $337.99 (Mon close $432.24). SPY below its 200-day (735.02), info only (guard off).

## Wed 2026-12-09

- 08:44 PRE-MARKET: Tue closes ERAS 17.23, ECO 87.00, RXO 29.48, SLS 16.70, SN 254.95, OKTA 223.47, SPY 724.36. Account at the Tue close $5106.88 (-87.77 on Tue); bench 6.6040 x 724.36 = $4783.67; AHEAD $323.21. All 6 stops OPEN (big cushions). News: RXO named a Gartner 4PL leader, SN adds HSA/FSA payments via Truemed, OKTA AI-agent identity articles, one macro Fed headline; nothing that triggers a sell. Hold all. No new dividends (ECO 11-20 $7.00 already in cash). Pre-market: OKTA 218.78 (-2.1%), others within 1%. Crypto: BTC 49,712 vs 50d 67,080; ETH 1,477 vs 1,931, both below, stay out. No empty slot, no refill. SPY 200d 735.02.
- 09:52 ENTRIES: none planned (no empty slot). All 6 stops OPEN. Account $5206.20 (+$99.55 today); bench 6.6040 x 726.32 = $4796.62; AHEAD $409.58. ERAS 18.05 (+4.7% today), SLS 17.68 (+5.9%), OKTA 219.71 (-1.7%).
- 10:18 MOVE: SLS +9.2% (18.23), no new headline in 24h; biotech up too (XBI +2.2%, IBB +1.1%). HOLD. Stop 10.98.
- 15:33 DAILY SUMMARY: ERAS 18.00 (+21.5% since buy), ECO 85.67 (+6.5%), RXO 29.42 (+3.6%), SLS 17.61 (+28.3%), SN 248.26 (+11.0%), OKTA 209.73 (-10.0%). Cash 686.01. Account $5133.89 (+2.7% vs $5,000), +$27.01 today. All stops OPEN.
- Bench 6.6040 x SPY 717.55 = $4738.67; AHEAD $395.23 (Tue close $323.21). SPY below its 200-day (735.17), info only (guard off).
- Thu 12-10 00:27 NEWS: SLS, Stocktwits/Yahoo RSS 'snaps 2-day losing streak: short interest hit 2026 low after Sellas' leukemia vaccine trial win'. Commentary on known news, not a sell trigger (no buyout/halt/fraud/bankruptcy/delisting). HOLD. Stop 10.98.

## Thu 2026-12-10

- 08:44 PRE-MARKET: Wed closes ERAS 18.02, ECO 86.13, RXO 29.52, SLS 17.62, SN 248.93, OKTA 208.56, SPY 724.75 (SPY rallied late after the 15:33 summary). Account at the Wed close $5141.34 (+34.46 on Wed); bench 6.6040 x 724.75 = $4786.25; AHEAD $355.09. All 6 stops OPEN. News: SLS short-interest/trial article (already logged), a Varonis/Proofpoint deal headline tagged under OKTA (not about OKTA); nothing that triggers a sell. Hold all. No new dividends. Pre-market: SPY 718.55 (-0.9%), OKTA 211.00 (+1.2%), ECO 87.10 (+1.1%), ERAS 17.75 (-1.5%). Crypto: BTC 48,065 vs 50d 66,375; ETH 1,470 vs 1,912, both below, stay out. No empty slot, no refill. SPY 200d 735.21. Tomorrow 15:51: sell everything (end of the paper month).
- 09:52 ENTRIES: none planned (no empty slot). All 6 stops OPEN. Account $5141.24 (-$0.80 today); bench 6.6040 x 723.51 = $4778.06; AHEAD $363.18. OKTA 205.59 (-11.8% since buy) is the weakest; its stop 186.41 is 9% below.
- 15:33 DAILY SUMMARY: ERAS 18.43 (+24.4% since buy), ECO 85.58 (+6.4%), RXO 29.11 (+2.5%), SLS 16.96 (+23.5%), SN 246.23 (+10.1%), OKTA 195.19 (-16.2%, stop 186.41 is 4.5% below). Cash 686.01. Account $5076.91 (+1.5% vs $5,000), -$64.43 today. All stops OPEN.
- Bench 6.6040 x SPY 706.03 (-2.6% today) = $4662.64; AHEAD $414.27 at 15:33 (Wed close $355.09; the last 27 minutes can move this). SPY below its 200-day (735.27), info only (guard off).

## Fri 2026-12-11 (last day)

- 08:44 PRE-MARKET. Thu official closes: ERAS 18.66, ECO 85.57, RXO 28.99, SLS 16.77, SN 246.83, OKTA 196.28, SPY 703.50.
  Account at the Thu close $5079.17 (-62.17 vs Wed). Bench 6.6040 x 703.50 = $4645.91. AHEAD $433.26.
  (Thu 15:33 said $414.27 ahead; SPY fell further into the close, so the lead grew.)
  Stops: all OPEN. OKTA 196.28 vs stop 186.41 (5.0% above).
  News since Thu: only sector commentary on OKTA (Jefferies 2027 cybersecurity outlook, "tech stocks buck the AI meltdown",
  Palo Alto CEO on threats). No deal, halt, fraud, bankruptcy or delisting news. HOLD all.
  ECO quoted 82.02 early (-4.8% vs Wed close), but tanker peers and oil move the same way (FRO -6.4%, DHT -4.8%,
  TNK -3.6%, XLE -4.6%, USO -5.3%): sector/oil move, not ECO news. HOLD.
  Crypto: BTC 46,674 vs 50d 65,658; ETH 1,447 vs 1,892. Stay out. SPY 200d 735.26, info only.
  Plan: hold to 15:51 ET, then sell everything at the live price.
- 09:52 ENTRIES: none (all 6 slots full, last day). Stops all OPEN; OKTA 193.87 vs stop 186.41 (3.8% above).
  Live: ERAS 18.86, ECO 80.95, RXO 29.21, SLS 16.61, SN 242.54, OKTA 193.87. Account $5032.04 (-47.13 today).
  Bench 6.6040 x SPY 704.12 = $4650.01. AHEAD $382.03.
- 13:18 NEWS: SN "CEO sold $190M of stock in 3 days" (247wallst). Insider selling, not a buyout, halt, fraud,
  bankruptcy or delisting. SN 243.55 (-1.3%) while XLY +1.4%, SPY +0.9%: a small lag, no panic. HOLD to the 15:51 sell-all.
- ~14:15 the cloud machine was replaced (new container). Branch and pushed history intact, plugin present; watcher restarted 14:17.
- 15:33 DAILY SUMMARY: all 6 stops OPEN. ERAS 17.86 (+20.6%), ECO 80.15 (+0.2% incl. $7 div), RXO 29.27 (+3.1%),
  SLS 16.20 (+18.0%), SN 239.04 (+6.9%), OKTA 195.78 (-16.0%). Account $4948.53 (-1.0% vs $5,000), -$130.64 today.
  Bench 6.6040 x SPY 706.95 = $4668.70 (-6.6%). AHEAD $279.83. SPY 200d 735.35, info only. Sell-all at 15:51.
- 15:51 SELL EVERYTHING (last day). Stops all OPEN before the sale. Sold at the live price (ticket.py fill):
  | sym | qty | entry | exit | P&L |
  |---|---|---|---|---|
  | ERAS | 50 | 14.81 | 17.95 | +157.00 |
  | ECO | 8 | 86.99 | 79.35 | -61.12 (+56.00 dividend, already in cash = -5.12) |
  | RXO | 26 | 28.40 | 29.31 | +23.66 |
  | SLS | 53 | 13.73 | 16.41 | +142.04 |
  | SN | 3 | 223.63 | 240.71 | +51.24 |
  | OKTA | 2 | 233.02 | 195.34 | -75.36 |
  Price P&L on these lots +$237.46. Cash $4,962.91 = -$37.09 (-0.74%) vs $5,000. No positions left.
  Bench at 15:51: 6.6040 x SPY 705.66 = $4,660.18 (-6.8%). AHEAD $302.73. Final report at 16:12 (uses SPY's official close).

## FINAL REPORT (Thu 11-12 to Fri 12-11, pretend $5,000)

**Result: $4,962.91 cash, -$37.09 (-0.74%). SPY: 6.6040 x 705.36 (official 12-11 close) = $4,658.20, -$341.80 (-6.84%).
We beat SPY by $304.71, but we did not make money.** (Bitcoin for comparison: 71,343 on 11-12 → 46,701 at 16:13 ET 12-11,
-34.5%, so $5,000 → about $3,273.)

Every trade (all fills recorded with ticket.py; pretend money):
| # | sym | qty | buy (date) | sell (date) | why sold | P&L |
|---|---|---|---|---|---|---|
| 1 | JNJ | 13 | 286.01 (11-12) | 283.74 (11-12) | day-trade stop (v1) | -29.51 |
| 2 | MRNA | 3 | 230.72 (11-13) | 206.28 (11-17) | crash guard | -73.32 |
| 3 | AMD | 1 | 537.26 (11-13) | 490.72 (11-17) | crash guard | -46.54 |
| 4 | VSXY | 6 | 106.86 (11-13) | 98.76 (11-17) | crash guard | -48.60 |
| 5 | VSXY | 7 | 94.68 (11-23) | 75.74 (12-03) | -20% stop (earnings gap) | -132.58 |
| 6 | ERAS | 50 | 14.81 (11-13) | 17.95 (12-11) | end of test | +157.00 |
| 7 | ECO | 8 | 86.99 (11-13) | 79.35 (12-11) | end of test | -61.12 (+56.00 dividend = -5.12) |
| 8 | RXO | 26 | 28.40 (11-13) | 29.31 (12-11) | end of test | +23.66 |
| 9 | SLS | 53 | 13.73 (11-23) | 16.41 (12-11) | end of test | +142.04 |
| 10 | SN | 3 | 223.63 (11-23) | 240.71 (12-11) | end of test | +51.24 |
| 11 | OKTA | 2 | 233.02 (12-03) | 195.34 (12-11) | end of test | -75.36 |
Total -$37.09. 4 winners, 7 losers. Two biotechs (ERAS + SLS) made +$299; everything else lost -$336.

By week (account vs the SPY benchmark, at each Friday close):
| week | account | SPY bench | winner |
|---|---|---|---|
| 1 (11-12 to 11-20) | $4,721.11 (-278.89) | $4,555.51 (-444.49) | us, by $166 (we lost less) |
| 2 (11-23 to 11-27) | $4,974.58 (+253.47) | $4,809.83 (+254.32) | tie (SPY by $0.85) |
| 3 (11-30 to 12-04) | $5,254.00 (+279.42) | $4,808.24 (-1.59) | us, by $281 |
| 4 (12-07 to 12-11) | $4,962.91 (-291.09) | $4,658.20 (-150.04) | SPY, by $141 |
Peak: $5,254 (+5.1%, 12-04). The last week gave back all of that gain.

Rule changes and why:
- v1 day trades (11-12): one JNJ trade, stopped out (-$29.51). Its backtest edge was barely positive.
- v2 swing setups (11-13, owner: "any rule, just make money"): retired the same night, before any trade. A 5-year study
  of 1,293 stocks found the chart setups and the per-stock "proof" did not beat SPY (research/FINDINGS.md).
- v3 12-1 momentum (from 11-13): 6 equal slots, hold to 12-11, -20% disaster stop. The only strategy in the study
  that beat SPY in both halves of 5 years.
- Crash guard (owner asked for a fix, 11-13): sold the 3 worst on 11-17 when SPY dipped under its 200-day; SPY closed
  back above it that same day (a whipsaw). Owner turned it off on 11-23 ("the guard is off"); the stops stayed.
- News watcher (owner asked for minute-by-minute news, 11-17): sell only on a buyout, halt, fraud, bankruptcy or
  delisting. None happened, so it never sold anything. It did stop us selling on noise (SN CEO stock sale, OKTA notes).

What worked: momentum found two big winners (ERAS +21%, SLS +20%); holding through headline noise; the -20% stops
capped VSXY's earnings crash; being partly in cash during week 1 lost less than SPY.
What didn't: we still lost money; 7 of 11 trades lost; the guard sold near a low and then sat out the rebound;
VSXY was held through its earnings report (a known gap risk); the OKTA refill fell 16%.
Honest read: one month and 11 trades prove nothing. The lead over SPY rests on two small, jumpy biotechs and on
week 1's cash, and that is close to luck. Do not put real money on this result alone.

Wrap-up (16:15 ET): news watcher stopped (no process left). Scheduled tasks: DELETED 01QYVfcb (09:52), 01H8KZFj (:17),
01Mm6LMT (15:33), 016bKygZ (final report), 011HsZPU (owner reminder: it never ran, the server stopped it for lack of
usage credits). PAUSED (enabled=false; deletion was not allowed here): 01SE34e5 (08:44), 01CXu5vw (:47),
01SvFUKh (15:51), 01VsikGP (weekly). A paused task never fires; the owner can delete them in the scheduled-tasks list.

# SECOND TEST: 2 weeks, rules v4 (Thu 2026-12-17 to the close on Wed 2026-12-30)

Owner, Wed 12-16: "run another 2 weeks". Fresh pretend $5,000 (portfolio.json cash reset from 4,962.91 to 5,000.00;
the first month's record stays above). Rules v4 in README: earnings rule, jumpy stocks get half a slot, guard off,
checks at 09:52 / 12:47 / 15:51 only (saves usage), no always-on watcher.

## Wed 2026-12-16 (after the close): pick for Thu 09:52

- `momentum_pick.py` on the 12-16 closes: 1,333 liquid stocks, top 10% = 133, 63 pass the filters.
- Dropped: MU (#6, reports earnings within days, and one share $802 > the $750 slot), BB (#24, "earnings ahead"),
  IRDM (#11, Rocket Lab's $8B takeover cleared the FCC 12-15: a pending buyout); 3rd+ biotech/pharma (TNGX, DFTX
  Definium, XERS, AMLX, REPL, CGON, XNCR, RLAY, TGTX); under $50M a day (OPTX, ETON, EVC, CLYM, PUBM, PRCH, FNKO, FOSL,
  STGW, MRVI, DCTH); same industry as a stronger pick (LFST and BTSG behind ACHC).
- Plan (slot $750, half $375; shares from the 12-16 close, recomputed at the live price at 09:52):
  | sym | what | 12-1 mom | weight | close | shares |
  |---|---|---|---|---|---|
  | ERAS | Erasca, biotech | +340% | 0.5 (biotech) | 18.50 | 20 |
  | TXG | 10x Genomics, lab tools | +249% | 0.5 (ATR 6.6%) | 71.67 | 5 |
  | ORKA | Oruka, biotech | +230% | 0.5 (biotech) | 121.75 | 3 |
  | ACHC | Acadia Healthcare, clinics | +172% | 1 | 34.37 | 21 |
  | TBBB | BBB Foods, grocery (Mexico) | +108% | 1 | 65.64 | 11 |
  | ZETA | Zeta Global, marketing software | +105% | 1 | 34.32 | 21 |
  | OKTA | Okta, security software | +102% | 0.5 (ATR 8.4%) | 209.54 | 1 |
  | SN | SharkNinja, appliances | +97% | 1 | 242.65 | 3 |
- News (5 days): ERAS and ORKA each closed a big share sale (12-15/12-16; ORKA's psoriasis data was strong, +15.6%
  on 12-16); TXG +17.5% on 12-16 with lab-tool stocks; ZETA $400M buyback and is buying Tealium ($525M); OKTA, SN,
  ACHC, TBBB nothing material. No buyout, halt or legal news on any pick.
- Earnings (VERIFIED, Nasdaq earnings calendar, owner allowed api.nasdaq.com 12-16): read every market day 12-17
  to 12-30 (105 reports in all). None of the 8 picks reports in the test. MU and BB both report 12-17 after the
  close, which confirms dropping them.
- Risk noted: healthcare is 2.5 of the 6 slots (ERAS, ORKA, TXG, ACHC); the rules allow it.
- Crypto: checked at 09:52 (BTC and ETH were far below their 50-day on 12-11).

## Thu 2026-12-17

- 09:52 BUYS (plan from 12-16, at the live price; news since 12-16 nothing material: TXG and ZETA follow-ups to
  Wednesday's jump and buyback, ERAS offering closed; earnings: none in the test, Nasdaq calendar):
  | sym | qty | entry | stop (-20%) | cost | weight |
  |---|---|---|---|---|---|
  | ERAS | 19 | 19.48 | 15.58 | 370.12 | 0.5 |
  | TXG | 5 | 73.90 | 59.12 | 369.50 | 0.5 |
  | ORKA | 3 | 122.24 | 97.79 | 366.72 | 0.5 |
  | ACHC | 21 | 34.43 | 27.54 | 723.03 | 1 |
  | TBBB | 11 | 66.00 | 52.80 | 726.00 | 1 |
  | ZETA | 20 | 35.88 | 28.70 | 717.60 | 1 |
  | OKTA | 1 | 212.52 | 170.01 | 212.52 | 0.5 |
  | SN | 3 | 247.05 | 197.64 | 741.15 | 1 |
  Invested $4,226.64, cash $773.36. ERAS opened +5.3% and ZETA +4.6% above Wednesday's close before we bought.
- **BENCHMARK (test 2): $5,000 in SPY at 709.62 (09:52 12-17) = 7.0460 shares.**
- Crypto: BTC 45,501 vs 50d 61,476; ETH 1,448 vs 1,780: both below, stay out.
- 12:49 midday: all stops OPEN, no material news (TXG expands UC San Diego research deal). Account $4,983.66 vs bench $5,049.52.
- 15:51 CLOSE: all 8 stops OPEN; news: only a ZETA "surges 91% in six months" opinion piece. ZETA +4.7%, SN +0.1%,
  OKTA -0.1%, ERAS -1.1%, TBBB -1.4%, ACHC -1.8%, ORKA -5.1%, TXG -5.7% since entry.
  Account $4,967.95 (-0.64%). Bench 7.0460 x SPY 716.52 = $5,048.60 (+0.97%). BEHIND by $80.64 (SPY rose 1% after our buys).

## Fri 2026-12-18

- 09:52: all 8 stops OPEN. News (18 h): ORKA closed its upsized $920M share sale; OKTA +5.4% at the open with
  sector/opinion pieces (Okta vs Fortinet, AI-selling survivors); ACHC "earnings estimates rise" (Zacks piece);
  SN recap. No buyout, halt, fraud, bankruptcy or delisting. No refills needed (8 of 8 held).
  Account $5,035.48 (+0.71%). Bench 7.0460 x SPY 719.47 = $5,069.39 (+1.39%). Behind by $33.91.
  Earnings re-check on the Nasdaq calendar failed (every day timed out, 3 tries each, ~10:05); the 12-16 read of
  every day to 12-30 found no report for any holding, and no headline mentions one. Retry at the next 09:52.
  Crypto: BTC 44,895 vs 50d 60,804; ETH 1,465 vs 1,765: both below, stay out.
- 12:49 midday: all stops OPEN, no material news. Account $5,044.04 vs bench $5,116.90 (behind $72.86).
- 15:51 CLOSE: all 8 stops OPEN. News: Wells Fargo raised its OKTA target to $245 (OKTA +5.2% today); OKTA
  post-quantum roadmap; SN on an IBD holiday-spending list. Nothing that triggers a sale.
  Account $5,089.16 (+1.78%). Bench 7.0460 x SPY 726.58 = $5,119.45 (+2.39%). BEHIND by $30.29.

### Test 2, weekly report 1 (Thu 12-17 to Fri 12-18, 2 market days, at 15:51)
- Account $5,089.16 (+$89.16, +1.8%) vs SPY benchmark $5,119.45 (+$119.45, +2.4%): SPY ahead by $30.
- Best: ZETA +8.1%, OKTA +5.4%, SN +2.6%, ACHC +2.5%. Worst: TXG -2.7%, ORKA -2.1%. No stop hit, no sale.
- Lesson: two days say nothing; SPY rose 1% in the hour after our buys, which is most of the gap. $773 cash
  (15%) also lags in a rising market.

## Mon 2026-12-21

- 09:52: all 8 stops OPEN. Weekend news: OKTA CFO sold $11.8M of stock (insider sale), new board member, opinion
  pieces; ZETA mentioned in a Palantir piece. No buyout, halt, fraud, bankruptcy or delisting: hold all, no refills.
  Account $5,113.15 (+2.26%). Bench 7.0460 x SPY 730.33 = $5,145.91 (+2.92%). Behind by $32.76.
  Earnings: Nasdaq calendar timed out again for all 7 days left (3rd failed try since 12-16); the 12-16 read found
  no holding reporting, and no headline mentions a report. Crypto: BTC 44,841 vs 50d 58,929; ETH 1,475 vs 1,722: out.
- 12:49 midday: all stops OPEN, no news. Account $5,092.60 vs bench $5,151.75 (behind $59.15).
- 15:51 CLOSE: all 8 stops OPEN; news: only opinion pieces (BofA on cybersecurity incl. OKTA; SN in a consumer list).
  Account $5,078.62 (+1.57%), -$10.61 today. Bench 7.0460 x SPY 731.10 = $5,151.33 (+3.03%). BEHIND by $72.71.

## Tue 2026-12-22

- 09:52: all 8 stops OPEN. News: ZETA CES 2027 programme; OKTA in sector/opinion pieces. Nothing that triggers a sale;
  no refills. Account $5,042.18 (+0.84%). Bench 7.0460 x SPY 727.53 = $5,126.18 (+2.52%). Behind by $84.00.
  Earnings: Nasdaq calendar unreachable again (all 6 days timed out); 12-16 read: none. Crypto: BTC 45,347 vs 50d
  58,305; ETH 1,471 vs 1,706: out.
- 12:49 midday: all stops OPEN, no material news. Account $5,023.06 vs bench $5,115.18 (behind $92.13).
- 15:51 CLOSE: all 8 stops OPEN. NEWS: SN -7.5% today, "FDA flags safety concerns / probes CryoGlow LED face masks"
  (14:51 and 15:34 headlines). A regulator looking at one product line is not a buyout, halt, fraud or SEC charge,
  bankruptcy or delisting, so the rules say HOLD; SN's -20% stop (197.64) is 15.7% below 234.45. TXG -6.1% and
  ERAS -3.9% today with no news.
  Account $4,977.75 (-0.44%), -$105.57 today. Bench 7.0460 x SPY 728.29 = $5,131.53 (+2.63%). BEHIND by $153.78.

## Wed 2026-12-23

- 09:52: all 8 stops OPEN. News: SN follow-ups on the FDA CryoGlow mask flag (injury reports; same story as
  yesterday, still not a sell trigger); ZETA/OKTA opinion and analyst pieces. No sale, no refills.
  Account $4,976.62 (-0.47%). Bench 7.0460 x SPY 730.74 = $5,148.79 (+2.98%). Behind by $172.17.
  Earnings: Nasdaq calendar unreachable again (5 of 5 days timed out); 12-16 read: none. Crypto: BTC 46,448 vs 50d
  57,740; ETH 1,493 vs 1,692: out.
- 12:48 midday: all stops OPEN, no material news. Account $5,004.28 vs bench $5,156.76 (behind $152.48).
- 15:51 CLOSE: all 8 stops OPEN. News: SN recap of yesterday's FDA notice (SN +3.6% today); OKTA opinion piece.
  Nothing that triggers a sale. ERAS +7.8% today with no news.
  Account $5,032.85 (+0.66%), +$48.52 today. Bench 7.0460 x SPY 733.89 = $5,171.02 (+3.42%). BEHIND by $138.17.

## Thu 2026-12-24 (early close 13:00)

- 09:52: all 8 stops OPEN. News: SN opinion pieces on the FDA mask review, one mentions an "index exit" (leaving a
  stock index is not a delisting from the exchange, so not a sell trigger); OKTA/ACHC general pieces. No sale, no
  refills. Account $5,090.05 (+1.80%). Bench 7.0460 x SPY 738.70 = $5,204.88 (+4.10%). Behind by $114.84.
  Earnings: Nasdaq calendar unreachable again (4 of 4 days timed out); 12-16 read: none. Crypto: BTC 48,940 vs 50d
  57,121; ETH 1,576 vs 1,676: out.
- 12:48 midday: all stops OPEN. News: Jefferies calls the SN sell-off a buying opportunity. Account $5,050.54 vs
  bench $5,208.90 (behind $158.35).
- 15:51 CLOSE (market closed 13:00; prices are the 13:00 close): all 8 stops OPEN. News: OKTA sector rally piece,
  ZETA customer-spend piece. Nothing that triggers a sale.
  Account $5,050.53 (+1.01%), +$6.17 today. Bench 7.0460 x SPY 740.23 = $5,215.66 (+4.31%). BEHIND by $165.13.

### Test 2, weekly report 2 (Thu 12-24, market shut Fri 12-25)

- Account $5,050.53 (+1.01%) vs SPY benchmark $5,215.66 (+4.31%). SPY is ahead by $165.13.
- Best: OKTA +8.4% (1 share, +$17.95); best in dollars ACHC +6.4% (+$45.99). Worst: TXG -4.2% (-$15.40);
  worst in dollars TBBB -2.5% (-$18.37).
- No stops hit, no sales, no refills in test 2 so far. 3 trading days left (12-28, 12-29, 12-30).

## Mon 2026-12-28

- 09:52: all 8 stops OPEN. Weekend news: an opinion piece says cyber names "like Okta" could be takeover targets for
  Microsoft/Alphabet (speculation, no deal announced, so not a sell trigger); SN mask consumer story and value
  pieces; ACHC/ZETA/OKTA opinion pieces. No sale, no refills.
  Account $5,043.60 (+0.87%). Bench 7.0460 x SPY 735.62 = $5,183.18 (+3.66%). Behind by $139.58.
  Earnings: Nasdaq calendar unreachable again (3 of 3 days timed out); 12-16 read: none. Crypto: BTC 48,431 vs 50d
  55,022; ETH 1,536 vs 1,625: out.
- 12:49 midday: all stops OPEN, no news. Account $5,024.55 vs bench $5,194.17 (behind $169.62).
- 15:51 CLOSE: all 8 stops OPEN, no new headlines. ERAS -3.6% today with no news.
  Account $5,019.82 (+0.40%), -$30.71 today. Bench 7.0460 x SPY 737.81 = $5,198.61 (+3.97%). BEHIND by $178.79.

## Tue 2026-12-29

- 09:52: all 8 stops OPEN. News: TXG to present at the J.P. Morgan Healthcare Conference (January, after the test);
  TXG mentioned in an ARK fund piece. No sale, no refills.
  Account $5,048.68 (+0.97%). Bench 7.0460 x SPY 737.71 = $5,197.90 (+3.96%). Behind by $149.23.
  Earnings: Nasdaq calendar unreachable again (2 of 2 days timed out); 12-16 read: none. Crypto: BTC 48,325 vs 50d
  54,495; ETH 1,551 vs 1,614: out.
- 12:48 midday: all stops OPEN. News: ERAS 3-month rally recap. Account $5,058.77 vs bench $5,185.57 (behind $126.80).
- 15:51 CLOSE: all 8 stops OPEN. News: OKTA +4.9% on a cybersecurity rally (Wyoming declared a cyber emergency).
  Not a sell trigger. ERAS -3.5% today with no news.
  Account $5,038.90 (+0.78%), +$10.91 today. Bench 7.0460 x SPY 736.23 = $5,187.48 (+3.75%). BEHIND by $148.58.

## Wed 2026-12-30 (last day of test 2)

- 09:52: all 8 stops OPEN. News: OKTA +7.3% this morning on the cybersecurity rally (Wyoming cyber emergency, AI
  attacks; sector and analyst pieces). Not a sell trigger. No sale, no refills (the test ends at today's 15:51).
  Account $5,064.73 (+1.29%). Bench 7.0460 x SPY 735.96 = $5,185.57 (+3.71%). Behind by $120.84.
  Earnings: Nasdaq calendar for 12-30 unreachable (timed out); 12-16 read: none. Crypto: not bought on the last day.
- 12:49 midday: all stops OPEN. News: more cybersecurity-rally pieces on OKTA. Account $5,000.08 vs bench
  $5,147.88 (behind $147.80).
- 15:51 CLOSE: all 8 stops OPEN, then SOLD EVERYTHING at the live price (ticket.py fill, 15:51:54-57 ET):

  | Stock | Shares | Bought | Sold | P&L |
  |---|---|---|---|---|
  | ERAS | 19 | 19.48 | 17.94 | -29.26 |
  | TXG | 5 | 73.90 | 71.42 | -12.40 |
  | ORKA | 3 | 122.24 | 112.78 | -28.38 |
  | ACHC | 21 | 34.43 | 36.20 | +37.17 |
  | TBBB | 11 | 66.00 | 63.08 | -32.12 |
  | ZETA | 20 | 35.88 | 36.38 | +10.00 |
  | OKTA | 1 | 212.52 | 253.90 | +41.38 |
  | SN | 3 | 247.05 | 243.00 | -12.15 |

  Total -$25.76. Cash $4,974.24 (-0.52%), positions.json empty. Bench 7.0460 x SPY 730.31 (15:51) = $5,145.76
  (+2.92%). BEHIND by $171.52. The final report (at 16:12) uses SPY's official close.

### TEST 2 FINAL REPORT (rules v4, Thu 12-17 to Wed 12-30)

- Nothing open: positions.json is empty, cash $4,974.24.
- Trades (8 buys on 12-17 09:52, 8 sells on 12-30 15:51; no stops hit, no news sales, no refills):
  ERAS -$29.26, TXG -$12.40, ORKA -$28.38, ACHC +$37.17, TBBB -$32.12, ZETA +$10.00, OKTA +$41.38, SN -$12.15.
- Ending balance $4,974.24 vs $5,000: -$25.76 (-0.52%).
- SPY benchmark: 7.0460 shares x official 12-30 close 729.74 = $5,141.75 (+2.84%). SPY won by $167.51.
- Did the v4 fixes help?
  - Earnings rule: never came into play (the 12-16 calendar read showed no reports for our 8 stocks; the Nasdaq
    calendar timed out at every later check, so later dates rest on that one read plus headlines). Untested.
  - Half slots for jumpy stocks (ERAS, TXG, ORKA, OKTA): mixed. They halved the ERAS and ORKA losses but also
    capped OKTA, the best stock, at 1 share. The four half-slot stocks lost -$28.66 together; at full size
    (whole shares of $750) they would have lost about -$15.94. No clear benefit this time.
- Both tests side by side: test 1 -0.74% (SPY -6.84%), test 2 -0.52% (SPY +2.84%). The picks made
  roughly nothing both times; test 1 only "won" because SPY fell.
- Verdict: over 4 weeks this momentum system showed no edge over simply holding SPY. Not ready for real money.

## Scheduled check-ins

Second test (rules v4), New York time, market days, into this chat. The final report pauses the three check-ins.

| id | when |
|----|------|
| trig_01SE34e59CYoFJFeQxuKh7BP | 09:52 check: stops, news, earnings rule, buys/refills (was the 08:44 pre-market) |
| trig_01CXu5vwBQK46E25FzWHKwRs | 12:47 midday check: stops, news (was hourly :47) |
| trig_01SvFUKhs3mbZtaaL6vDwfrw | 15:51 close check: stops, news, day summary; weekly report Fri 12-18 and Thu 12-24; sell all Wed 12-30 |
| trig_01W3xiarv15aMP4o2ZhFeujm | once, Wed 2026-12-30 16:12: final report, then pause the three above |
| trig_01VsikGPHoRDWNsykG3BnLWj | paused (old weekly report; not used) |

First month's tasks: 09:52 (01QYVfcb), :17 (01H8KZFj), 15:33 (01Mm6LMT), final report (016bKygZ) and the reminder
(011HsZPU) were deleted on 12-11.
