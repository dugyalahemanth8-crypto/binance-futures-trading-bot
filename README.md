# Binance Futures Trading Bot (Testnet)

## 📌 Overview
This is a simplified Python-based trading bot that interacts with **Binance USDT-M Futures Testnet**. The application allows users to:
* Place **MARKET** orders
* Place **LIMIT** orders
* Support both **BUY** and **SELL**
* Validate CLI inputs
* Log API requests and responses
* Handle API and validation errors properly

This project was built as part of the Python Developer Application Task.

---

## 🏗 Project Structure
```
trading_bot/
│
├── bot/
│   ├── client.py          # Binance client wrapper
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   ├── logging_config.py  # Logging configuration
│
├── logs/
│   └── trading_bot.log    # Log file (API logs)
│
├── cli.py                 # CLI entry point
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📋 Prerequisites
* Python 3.7 or higher
* Binance Futures Testnet account ([Register here](https://testnet.binancefuture.com))
* Valid testnet API keys

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository
```bash
git clone https://github.com/dugyalahemanth8-crypto/binance-futures-trading-bot.git
cd binance-futures-trading-bot
```

---

### 2️⃣ Create virtual environment
```bash
python -m venv venv
```

Activate it:

**Windows (PowerShell):**
```bash
venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```bash
venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

---

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

---

### 4️⃣ Create `.env` file
Create a `.env` file in the root directory:
```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_secret_key_here
```

**Important:** Get your API keys from [Binance Futures Testnet](https://testnet.binancefuture.com)

---

## 🚀 How to Run

### ▶️ Place MARKET Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.005
```

---

### ▶️ Place LIMIT Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.005 --price 20000
```

---

## 🖥 Example Output

### Order Request Summary
```
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.005
```

### Order Response
```
Order ID: 12217928996
Status: NEW
Executed Quantity: 0.000
Average Price: 0.00
Order placed successfully!
```

---

## 📝 Logging
All API requests, responses, and errors are logged in:
```
logs/trading_bot.log
```

Example log entry:
```
2026-02-12 21:55:00 - INFO - Order Request: ...
2026-02-12 21:55:02 - INFO - Order Response: ...
```

---

## ✅ Features Implemented
* Structured project architecture
* CLI-based input using argparse
* Market & Limit order support
* BUY and SELL support
* Input validation
* API error handling
* Network exception handling
* File-based logging
* Clean separation of concerns

---

## ⚠️ Assumptions
* Binance Futures USDT-M Testnet account is active
* API keys are valid
* Internet connection is stable
* Only BTCUSDT tested (easily extensible to other symbols)

---

## 📦 Requirements
* Python 3.7+
* python-binance
* python-dotenv

Install via:
```bash
pip install -r requirements.txt
```

---

## 📧 Submission
This project includes:
* Source code
* requirements.txt
* README.md
* Log files (Market + Limit orders)

---

## 📄 License
This project is open source and available under the [MIT License](LICENSE).
