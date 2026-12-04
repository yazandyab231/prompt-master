# Setting up your crypto assistant

This takes about 30-45 minutes once. If you can, do it together with your son the first time.

**What it does:** every morning Claude tells you how Bitcoin, Ethereum and Solana are doing, what you own, whether you are up or down, and the big news. If you ask, it can **suggest** a buy or a sell. **It can never buy or sell by itself.** You approve every order yourself by typing `YES` in a separate window on your computer.

**First you practise with fake money** (Binance "testnet") for 2 to 4 weeks. Only after that do you decide whether to use real money.

---

## Part 1: Install two programs

### 1. Python (the language the assistant is written in)
- Go to **python.org/downloads** and click the big yellow **Download Python** button.
- Open the downloaded file and click through the installer.
  - **Windows:** on the first screen, tick **"Add python.exe to PATH"** before clicking Install.
- Check it worked:
  - **Mac:** open **Terminal** (press Cmd + Space, type `Terminal`, press Enter). Type `python3 --version` and press Enter. You should see `Python 3.something`.
  - **Windows:** open **Command Prompt** (press the Windows key, type `cmd`, press Enter). Type `py --version` and press Enter.

### 2. The Claude desktop app
- Go to **claude.ai/download**, install it and sign in. You need a paid plan that includes **Claude Code** (Pro or Max).

## Part 2: Put the assistant folder on your computer

1. Your son will send you the **crypto-assistant** folder (or a link to download it as a ZIP; unzip it by double-clicking).
2. Move the folder into your **home folder**:
   - **Mac:** in Finder, press Cmd + Shift + H. That opens your home folder (the one with the house icon). Drag `crypto-assistant` into it.
   - **Windows:** put it in `C:\Users\<your name>\`.
3. The folder must be named exactly `crypto-assistant`.

## Part 3: Get your PRACTICE key (fake money)

The practice exchange uses a free GitHub account to sign in.

1. If you have no GitHub account, make one at **github.com/signup** (free).
2. Go to **testnet.binance.vision** and click **Log In with GitHub**.
3. Click **Generate HMAC_SHA256 Key**. Give it a name like `assistant` and confirm.
4. You will see an **API Key** and a **Secret Key**. **Leave this page open.** The secret is shown only once.

### Save the key (in YOUR window, never in Claude)

5. Open **Terminal** (Mac) or **Command Prompt** (Windows) and type these lines, pressing Enter after each:

   **Mac:**
   ```
   cd ~/crypto-assistant
   python3 assistant.py setup-keys testnet
   ```
   **Windows:**
   ```
   cd %USERPROFILE%\crypto-assistant
   py assistant.py setup-keys testnet
   ```
6. It asks for the **API Key**: copy it from the web page, paste it, and press Enter. **Nothing appears on screen while you paste. That is normal and on purpose.**
7. It asks for the **Secret Key**: do the same.
8. You should see **"Saved. Binance accepted the key"**. If not, read the message, or send a photo of the screen to your son. **Do not send the keys themselves.**
9. Check everything: `python3 assistant.py check` (Windows: `py assistant.py check`). Every line should say OK or accepted.

> **Never paste a key into Claude, an email or a chat.** If you ever think a key leaked, delete it on the Binance website and make a new one.

## Part 4: Open the assistant in Claude

1. Open the **Claude** app and click **Code** (on the left or at the top).
2. Choose to work on **your computer** (local), **not** in the cloud. Pick the folder **crypto-assistant** in your home folder.
3. If Claude asks whether you trust this folder, say **Yes**.
4. Type: `What are your rules?`
   Claude should answer that it can only *propose* orders and that you approve them in your own window. If it does not mention this, stop and tell your son.

## Every morning

In Claude (in the crypto-assistant folder), type:

> **morning report**

You get prices, how they moved in the last day and the last week, the trend, what you own, your profit or loss, and the main news. Where Claude is not sure, it says "unsure".

If it asks permission to run a command such as `python3 assistant.py report`, that is fine: click **Allow**.

## When you want to trade

1. Ask Claude, for example: *"Any ideas today?"* or *"Should I buy some Solana with 100 dollars?"*
2. Claude explains its idea, what could go wrong, and how much you could lose. It saves a **proposal**. **Nothing is bought yet.**
3. To approve it, open **your own Terminal / Command Prompt** (not inside Claude) and type:

   **Mac:**
   ```
   cd ~/crypto-assistant
   python3 assistant.py approve
   ```
   **Windows:**
   ```
   cd %USERPROFILE%\crypto-assistant
   py assistant.py approve
   ```
4. It shows **exactly** what will happen: PRACTICE or REAL MONEY, the coin, the amount, and the **stop-loss**. A stop-loss is an automatic sell if the price falls to a set level, so a loss stays limited.
5. Type **YES** (capital letters) and press Enter to go ahead.
   Type **NO** to throw the idea away. Press **Enter** alone to decide later.
   Anything else means no.
6. Ideas expire after **60 minutes**, because prices move. If one expired, just ask Claude again.

> If Claude says "yes, done" or "I bought it", that is wrong. Claude cannot buy. Only your YES in your own window places an order. To see what really happened, run `python3 assistant.py status`.

## Practice for 2-4 weeks

- Use it every day as if it were real money, with amounts you would really use.
- The practice exchange **wipes everything about once a month**. That is normal. Your practice record is kept on your computer: `python3 assistant.py journal`.
- Practice prices can differ a little from the real market. The report always uses the **real** market prices.

## Moving to real money (only when you are ready)

Do this only after at least 2 weeks of practice, and only if you are comfortable. Real money can be lost. Never put in money you cannot afford to lose.

1. On **binance.com**, sign in, then go to **Profile icon > Account > API Management > Create API > System generated**.
2. Name it `assistant`, then confirm with your 2-step code.
3. Click **Edit restrictions**:
   - **Enable Reading**: on.
   - **Enable Spot & Margin Trading**: on. (The assistant only does Spot, never Margin.)
   - **Enable Withdrawals**: **OFF. Never turn this on.**
   - **Restrict access to trusted IPs only**: choose this, and type in your home internet's IP address. You can find it by searching "what is my IP" in Google.
   - Click **Save**.
4. In your own Terminal: `python3 assistant.py setup-keys live` (Windows: `py ...`), and paste the two keys as before. The assistant **refuses** a live key if withdrawals are on or the IP is not restricted.
5. Then `python3 assistant.py go-live`, and type `REAL MONEY` when asked.
6. The largest single buy is **100 USDT** at first. Your son can change this limit.
7. To go back to practice at any time: `python3 assistant.py practice`.

**If it suddenly says the key is not accepted:** your home internet's IP address has probably changed (this happens after router restarts with many providers). Look up your IP again and update it in Binance > API Management > Edit restrictions.

## If something goes wrong

- **"Service unavailable from a restricted location"**: Binance does not serve your country or internet connection. The assistant cannot work there. Do not use a VPN to get around it.
- **"THE STOP-LOSS DID NOT" (in capital letters)**: your coins have no protection. Ask Claude for a new stop-loss proposal right away and approve it, or set one in the Binance app.
- **Anything else**: run `python3 assistant.py status`, then send your son a photo of the screen. Never send the keys.
