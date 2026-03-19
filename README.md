#  Binance Futures Testnet Trading Bot

A simple CLI-based trading bot built in Python that allows users to place MARKET and LIMIT orders on Binance Futures Testnet (USDT-M). The project demonstrates clean architecture, input validation, logging, and error handling.

---

## 📌 Features

*  Place **MARKET** and **LIMIT** orders
*  Supports **BUY** and **SELL**
*  CLI-based input using arguments
*  Input validation (symbol, side, type, quantity, price)
*  Structured project architecture
*  Logging of requests, responses, and errors
*  Exception handling for API and user errors

---

##  Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance client setup
│   ├── orders.py          # Order placement logic
│   ├── validators.py      # Input validation
│   ├── logging_config.py  # Logging setup
│
├── logs/
│   └── bot.log            # Log file
│
├── cli.py                 # CLI entry point
├── test-connection.py     # API connection test
├── requirements.txt
├── .gitignore
└── README.md
```

---

##  Setup Instructions

### 1️ Clone Repository

```
git clone https://github.com/YOUR_USERNAME/binance-trading-bot.git
cd binance-trading-bot
```

### 2️ Install Dependencies

```
pip install -r requirements.txt
```

### 3️ Configure Environment Variables

Create a `.env` file in the root directory:

```
API_KEY=your_api_key
API_SECRET=your_api_secret
```

⚠️ Use Binance Futures **Testnet API keys only**

---

## 🔑 Get Testnet API Keys

1. Go to: https://testnet.binancefuture.com
2. Create/Login account
3. Generate API Key
4. Enable Futures Trading
5. Copy API Key & Secret

---

##  Test Connection

```
python test-connection.py
```

Expected output:

```
Connection Successful
USDT Balance: XXXX
```

---

##  Usage

### MARKET Order

```
python cli.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.002
```

---

### LIMIT Order

```
python cli.py --symbol BTCUSDT --side SELL --order_type LIMIT --quantity 0.002 --price 70000
```

---

##  Output

The CLI prints:

* Order summary
* Order ID
* Status
* Executed quantity
* Average price (if available)

---

##  Logging

All API interactions are logged in:

```
logs/bot.log
```

Includes:

* Order requests
* API responses
* Errors

---

##  Important Notes

* Minimum order value must be ≥ 100 USDT (Binance rule)
* LIMIT orders must respect market price ranges
* Use only **Testnet**, not real trading

---

# Assumptions

* User has valid Binance Futures Testnet account
* API keys are correctly configured
* Python 3.x environment is available

---

## Future Improvements (Optional)

* Add Stop-Loss / OCO orders
* Build a web UI using Flask
* Add real-time price fetching
* Improve CLI UX with prompts

---

##  Author

**Aditya Kawale**

---

## 📜 License

This project is for educational and evaluation purposes.
