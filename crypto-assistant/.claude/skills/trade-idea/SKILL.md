---
name: trade-idea
description: Propose a BTC, ETH or SOL buy (always with a stop-loss), a sell, a stop-loss change or a cancel, for the owner to approve himself in his own Terminal. Use only when he asks for trade ideas or asks to buy, sell, move a stop-loss or cancel an order.
---

# Trade ideas: propose, never place

You can only PROPOSE. A proposal orders nothing. He approves it himself by typing YES in his own Terminal. Re-read the hard rules in CLAUDE.md before you start.

## 1. Look before proposing

Run `python3 assistant.py report` (Windows `py`). Work only from its numbers and from news you actually found and dated.

## 2. Decide honestly, out loud

Give him, in plain words:
- **What you would do and why**, in 2-3 sentences. "Nothing today" is a fine answer and often the right one.
- **What would prove it wrong.** For example: "if BTC closes below $47,000 the idea has failed, and that is where the stop-loss sits."
- **How sure you are**: low, medium or high, and why. When signals disagree (price below the averages, news mixed), say "unsure" and lean towards doing nothing or something small.
- **The worst case in money**: roughly (price - stop) x quantity, plus fees, plus "more if the price drops fast past the stop".

Do not chase a coin that jumped more than 10% in 24 hours. Do not average down into a falling coin without saying plainly that this is what it is. You cannot predict prices, and you must not sound like you can.

## 3. Size it modestly

- The tool refuses any single buy above the limit in his config (practice default 1000 USDT, real-money default 100 USDT).
- Within that, keep one buy to at most about 10% of his cash, and suggest less when you are unsure.
- Stop-loss: usually 5-10% below the price for BTC and ETH, 8-12% for SOL. The tool only accepts 1-15%. Prefer `--stop-pct` in practice mode, because testnet prices can differ from the real market.

## 4. Write the proposal

```
python3 assistant.py propose buy SOL 100 --stop-pct 8 --reason "SOL is back above its 50-day average with high volume; small test position, the stop-loss limits the loss to about 8 USDT."
python3 assistant.py propose sell BTC all --reason "..."
python3 assistant.py propose sell ETH 0.05 --reason "..."
python3 assistant.py propose stop BTC all --stop 47000 --reason "move the stop-loss up to lock in part of the gain"
python3 assistant.py propose cancel BTCUSDT 123456 --reason "..."
```

The `--reason` is what he reads when approving: one or two plain sentences, no jargon, honest about risk.

## 5. Hand it over, and stop

Tell him clearly:

> Nothing has been bought or sold. If you want this, open your own Terminal window and type:
> `cd ~/crypto-assistant` and then `python3 assistant.py approve`
> It shows exactly what will happen and only goes ahead if you type YES. The idea expires in 60 minutes.

On Windows the commands are `cd %USERPROFILE%\crypto-assistant` and `py assistant.py approve`, in Command Prompt.

Then stop. Do not say "done" or "bought". If he answers "yes" in this chat, remind him kindly that the YES has to be typed in his Terminal. You cannot do it for him, and that is on purpose.

Afterwards you may run `status` to see what actually happened, and report exactly that.

To take back an idea you proposed: `python3 assistant.py withdraw <id>`.
