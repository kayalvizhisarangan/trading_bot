# Binance Futures Testnet Trading Bot

A simple Python CLI trading bot for placing orders on Binance Futures Testnet (USDT-M).

## Project Structure

```
trading_bot/
  bot/
    __init__.py
    client.py          # Binance API wrapper (signs and sends requests)
    orders.py          # Order placement logic and response printing
    validators.py      # Input validation
    logging_config.py  # Logger setup
  cli.py               # CLI entry point (argparse)
  requirements.txt
  .env.example
  logs/
    trading_bot.log    # Auto-created on first run
```

---

## Setup

### 1. Get Testnet API Keys

1. Go to [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Log in with your GitHub account
3. Click **API Key** at the top → copy your API Key and Secret

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create your `.env` file

```bash
cp .env.example .env
```

Edit `.env` and paste your keys:

```
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

---

## How to Run

### Place a MARKET BUY order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a LIMIT SELL order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

### Place a MARKET SELL order

```bash
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.01
```

---

## Example Output

```
---- Order Summary ----
  Symbol     : BTCUSDT
  Side       : BUY
  Order Type : MARKET
  Quantity   : 0.001
-----------------------

---- Order Response ----
  Order ID     : 3851290
  Symbol       : BTCUSDT
  Status       : FILLED
  Side         : BUY
  Type         : MARKET
  Orig Qty     : 0.001
  Executed Qty : 0.001
  Avg Price    : 67423.50
------------------------

✓ Order placed successfully!
```

---

## Logging

Logs are saved to `logs/trading_bot.log` automatically.

- Console shows INFO level and above
- Log file captures DEBUG level (full request/response details)

---

## Assumptions

- Only USDT-M Futures on the **testnet** are supported
- LIMIT orders require `--price`; MARKET orders do not use price
- Quantities must be positive numbers; check Binance minimum lot sizes for each symbol
- API keys must have Futures trading permission enabled
