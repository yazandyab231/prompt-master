# Crypto assistant (BTC / ETH / SOL on Binance Spot)

A local assistant for one person, run in Claude Code (desktop app Code tab, local session, or the `claude` CLI) on **their own computer**. Claude writes a morning report and may **propose** orders. Only the owner can **approve** them, by typing `YES` in their own terminal. It starts on the Binance Spot Testnet (practice money).

- **For your dad:** [SETUP-FOR-DAD.md](SETUP-FOR-DAD.md), a plain step-by-step guide.
- **For Claude:** [CLAUDE.md](CLAUDE.md) (hard rules), `.claude/skills/morning-report`, `.claude/skills/trade-idea`, and `.claude/settings.json` (permission deny rules).
- **The tool:** `assistant.py`, a single file using only Python's standard library (3.9+). Nothing to `pip install`.

## Why not Binance's official MCP server?

Binance launched an official, hosted **Binance MCP Server** (`agent.binance.com/mcp/agentic`) as part of "Binance Agent OS" in August 2026. Claude Code and Claude Desktop are listed as supported clients. What I could confirm, and what I could not:

| | Official Binance MCP | This assistant |
|---|---|---|
| Auth | OAuth, no key stored locally (per Binance FAQ as reported) | HMAC key, stored on his computer (mode 600) |
| Where trades happen | a separate **Agentic sub-account** with real funds | his Spot account |
| **Testnet / practice** | **none found** | **yes, the default** |
| Withdrawals | no withdrawal scope (reported) | key refused if withdrawals are on |
| Approval of each order | reportedly a confirmation step exists, but in the chat. **Unverified**: Binance's docs pages blocked automated reading, and the claim comes from third-party write-ups | typed `YES` in a terminal Claude cannot reach |

Because the plan needs 2-4 weeks on the testnet first, and an approval that Claude cannot fake, I built a small local tool. **Revisit the official server before going live.** If Binance confirms a hard per-order user confirmation that the AI cannot answer, plus sub-account isolation, it may be the better long-term option, since no key would sit on his disk. I am **unsure** about its exact confirmation behaviour, so I did not rely on it.

I did not use the third-party `binance-mcp-server` packages on npm/PyPI either. Each one is someone else's code holding his trading key.

## How approval works, and its limits

Layers, from strongest to weakest:

1. **The key itself.** Withdrawals are OFF and the key is IP-restricted. On live, `approve` and `setup-keys` call `/sapi/v1/account/apiRestrictions` and **refuse** unless `enableWithdrawals == false` and `ipRestrict == true`. Even a fully compromised agent cannot move coins off Binance.
2. **Caps.** At most 1000 USDT per buy on testnet and 100 USDT on live (`max_order_quote` in `~/.crypto-assistant/config.json`). Only BTC/ETH/SOL. Stop-loss between 1% and 15% below the price. Proposals expire after 60 minutes.
3. **Human-only commands.** `approve`, `setup-keys` and `go-live` refuse when `CLAUDECODE` or any `CLAUDE_CODE_*` variable is set (Claude Code sets `CLAUDECODE=1` in every command it runs; this is documented). They also refuse unless stdin and stdout are a real terminal. The prompt only accepts exactly `YES`.
4. **Claude Code permissions** (`.claude/settings.json`). These are deny rules for those commands, for reading the key files, for editing `assistant.py`, `CLAUDE.md`, `.claude/**` and `~/.crypto-assistant/**`, and for any command containing `/api/v3/order`. Bypass mode is disabled. Claude Code's docs say deny rules apply in every mode, including bypass.
5. **Instructions** (`CLAUDE.md` and the skills): never place orders, never treat a chat "yes" as approval, never handle keys.

**Honest limit:** layers 3-5 run on the same computer, under the same user account as Claude. Claude Code's own docs say permission rules "are not a security boundary". A deliberately adversarial agent with shell access could, in principle, write its own signing code using the key file. The deny rules block the obvious routes (`cat` of the key, editing the script), but not a script that opens the file itself. These layers stop accidents and drift, not a determined attacker. The real backstop is layer 1, plus only keeping on Binance what he can afford to lose. A stronger design would run the approver under a separate OS user that owns the key file. I judged that too complex for him to maintain; say if you want it.

Also note: IDE terminals (VS Code etc.) set `CLAUDECODE=1` too, so `approve` refuses there. He must use the plain Terminal / Command Prompt. The setup guide says so.

## What the report uses

- **Real-market data** (`data-api.binance.vision`, public, no key) in both modes. This gives price, 24h change (rolling), 7-day change (price vs the open of the hourly candle 7 days ago), 50/200-day simple moving averages of **closed** daily candles, and 24h quote volume vs the 30-day average.
- **Holdings and P/L** from the account's own exchange (testnet or live). P/L uses the average-cost method over `myTrades` on the COIN/QUOTE pair, paged in full. It marks as **UNSURE**:
  - coins whose cost is unknown (deposits, bought on another pair or with Convert, or testnet starting balances);
  - fees paid in BNB.
- **News** comes from Claude's web search, with source and date. It says "unconfirmed" or "no major news found" rather than guessing.

## Things that may not fit his situation (please check)

- **Country.** Binance blocks some countries, including the US (Binance.US is a different exchange with a different API and no testnet; this tool does not support it). If his connection is blocked, `check` prints "restricted location". (This cloud container is in a blocked region, so I could not call the testnet or the live trading API from here.)
- **EU / EEA.** USDT trading may be restricted for EEA users. If so, set `"quote": "USDC"` in `~/.crypto-assistant/config.json` (BTCUSDC, ETHUSDC and SOLUSDC exist).
- **Dynamic home IP.** An IP-restricted key stops working when his ISP changes his IP. The guide explains how to update it.
- **Testnet.** It wipes about monthly without notice; keys survive (Binance testnet docs). The local `journal.jsonl` keeps his practice record across wipes. Testnet prices can drift from the real market: proposals prefer `--stop-pct`, and `approve` warns if the gap is over 3%.
- **Testnet key permissions.** I am not sure whether testnet keys need trading switched on. `setup-keys` and `check` warn if `canTrade` is false.
- **Desktop app.** Claude Code's docs don't say explicitly that the desktop Code tab loads project `.claude/settings.json` and skills. The setup guide has him ask "What are your rules?" as a check. Run `/permissions` once to confirm the deny rules are listed.
- **Scheduling.** The report runs on demand ("morning report"). I did not set up an automatic daily run, because I am unsure how reliably local scheduled tasks run in the desktop app.

## Commands

| Command | Who | What |
|---|---|---|
| `check` | anyone | connectivity, clock, key accepted, live-key safety |
| `market [--json]` | Claude | real-market numbers |
| `report` | Claude | market + holdings + P/L + proposals + practice scorecard |
| `status`, `journal`, `pending` | Claude | read-only |
| `propose buy COIN SPEND --stop P \| --stop-pct N --reason "..."` | Claude | saves a proposal, orders nothing |
| `propose sell COIN QTY\|all`, `propose stop COIN QTY\|all --stop...`, `propose cancel SYMBOL ORDERID` | Claude | same |
| `withdraw ID` | Claude | deletes a proposal |
| `approve` | **owner, own terminal** | shows each proposal checked against the exchange now; `YES` places it |
| `setup-keys testnet\|live` | **owner** | hidden input, verified with Binance before saving |
| `go-live` | **owner** | needs 14+ days of testnet trading in the journal, a safe live key, and typing `REAL MONEY` |
| `practice` | anyone | back to testnet |

What `approve` does for each kind:
- **buy**: a MARKET buy with `quoteOrderQty`, then a `STOP_LOSS` sell (it becomes a market sell when triggered, so it fills in a fast drop; it falls back to `STOP_LOSS_LIMIT` if the symbol lacks it). The stop covers the quantity actually received, net of fees taken in the coin and floored to the lot step. If the stop fails twice, it prints a loud warning, the journal records it, and the report flags coins without a stop.
- **sell**: cancels the stop-losses that lock the coins, sells at market, and re-places a stop on any remainder at the old stop price.
- **stop**: replaces the existing stop-losses for that coin.
- **cancel**: cancels one order, with a warning if it is a stop-loss.

Every order sends a `newClientOrderId` derived from the proposal ID, and a proposal is deleted before execution, so the same proposal cannot place twice. Binance error `-1007` (status unknown) is never retried blindly.

## Tests

```
cd crypto-assistant
python3 -m unittest discover -s tests -v
```

24 tests, no network. They cover:
- HMAC signing against the example in Binance's docs;
- SMA, 7-day change and trend against independent maths on real saved responses;
- average-cost P/L and stop-price rules;
- full end-to-end runs against `tests/fake_binance.py`, a fake exchange that checks signatures, API key, recvWindow, lot step and balances like Binance does. Approvals are typed through a real pseudo-terminal.

The tests check that Claude's environment cannot run `approve`, `setup-keys` or `go-live`, and that only an exact `YES` orders. I also broke each of those two gates on purpose to confirm a test fails.

**Not tested:** real testnet or live order placement, because Binance blocks the cloud region I worked from. The first real check is his first `check` and a small practice buy. Watch that one together.

## Files on his computer

`~/.crypto-assistant/` (mode 700): `keys-testnet.json`, `keys-live.json` (mode 600), `config.json`, `proposals/`, `journal.jsonl`.
