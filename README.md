# 🏏 SIXR AUTO BOT

<div align="center">

[![Website](https://img.shields.io/badge/Website-SixR%20Cricket-blue?style=for-the-badge&logo=cricket&logoColor=white)](https://powerplay.sixrcricket.com?ref=4B782E1A)
[![GitHub](https://img.shields.io/badge/GitHub-Sixr--Auto--Bot-black?style=for-the-badge&logo=github)](https://github.com/febriyan9346/Sixr-Auto-Bot)

**🌐 Play Now: [https://powerplay.sixrcricket.com?ref=4B782E1A](https://powerplay.sixrcricket.com?ref=4B782E1A)**

*Automated bot for SIXR Cricket — Daily Check-in, Spin, and Smart Betting*

</div>

---

## ✨ Features

- ✅ **Auto Daily Check-in** — Claim your daily points automatically
- 🎰 **Auto Daily Spin** — Spin to earn bonus points every day
- 🏏 **Auto Smart Betting** — Analyzes odds and places bets on available matches
- 🔄 **Multi-Account Support** — Run multiple accounts in a single cycle
- 🌐 **Proxy Support** — Rotate proxies per account for better stability
- ⏱️ **Auto Cycle** — Repeats every 24 hours automatically
- 🎨 **Colorful Logging** — Clear, color-coded console output

---

## 📋 Requirements

- Python 3.8+
- pip packages:
  - `requests`
  - `pytz`
  - `colorama`

---

## 🚀 Installation

**1. Clone the repository:**
```bash
git clone https://github.com/febriyan9346/Sixr-Auto-Bot.git
cd Sixr-Auto-Bot
```

**2. Install dependencies:**
```bash
pip install requests pytz colorama
```

**3. Prepare your files:**

Create `accounts.txt` — one Bearer token per line:
```
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

*(Optional)* Create `proxy.txt` — one proxy per line:
```
http://user:pass@ip:port
http://ip:port
```

---

## ▶️ Usage

```bash
python bot.py
```

Then select your mode:
- `1` — Run **with proxy** (uses `proxy.txt`)
- `2` — Run **without proxy**

---

## 🔑 How to Get Your Token

1. Open [https://powerplay.sixrcricket.com?ref=4B782E1A](https://powerplay.sixrcricket.com?ref=4B782E1A)
2. Login to your account
3. Open **DevTools** → **Network** tab
4. Look for any API request and copy the `Authorization: Bearer <token>` value
5. Paste the token into `accounts.txt`

---

## 📁 File Structure

```
Sixr-Auto-Bot/
├── bot.py          # Main bot script
├── accounts.txt    # Bearer tokens (one per line)
├── proxy.txt       # Proxies (one per line, optional)
└── README.md       # This file
```

---

## ⚠️ Disclaimer

This bot is for **educational purposes only**. Use at your own risk. The developer is not responsible for any account bans or losses incurred.

---

## 👨‍💻 Author

**FEBRIYAN** — [GitHub](https://github.com/febriyan9346)

---

## 💰 Support Us with Cryptocurrency

You can make a contribution using any of the following blockchain networks:

| Network | Wallet Address |
|---------|---------------|
| **EVM** | `0x216e9b3a5428543c31e659eb8fea3b4bf770bdfd` |
| **TON** | `UQCEzXLDalfKKySAHuCtBZBARCYnMc0QsTYwN4qda3fE6tto` |
| **SOL** | `9XgbPg8fndBquuYXkGpNYKHHhymdmVhmF6nMkPxhXTki` |
| **SUI** | `0x8c3632ddd46c984571bf28f784f7c7aeca3b8371f146c4024f01add025f993bf` |
