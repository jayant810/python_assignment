# Binance Futures Testnet Trading Bot

A simplified Python application for placing orders on the Binance Futures Testnet (USDT-M). This bot supports MARKET, LIMIT, and STOP_MARKET orders with robust logging and input validation.

## Features
- **Order Types**: MARKET, LIMIT, and STOP_MARKET (Bonus).
- **Sides**: Support for both BUY and SELL.
- **Validation**: Strict CLI input validation for symbols, quantity, and price.
- **Logging**: Detailed logging of all API requests and responses to `trading_bot.log`.
- **Structured Code**: Clean separation between CLI, API Client, and Business Logic.

## Prerequisites
- Python 3.8+
- Binance Futures Testnet account and API credentials. Register [here](https://testnet.binancefuture.com/).

## Setup Instructions

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/yourusername/python_assingnment.git
    cd python_assingnment
    ```

2.  **Create and activate a virtual environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure API Credentials**:
    - Copy `.env.example` to `.env`:
      ```bash
      cp .env.example .env
      ```
    - Edit `.env` and add your `BINANCE_API_KEY` and `BINANCE_API_SECRET`.

## Usage Examples

### 1. Place a MARKET Order
Places a market order to buy 0.001 BTCUSDT.
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### 2. Place a LIMIT Order
Places a limit order to sell 0.001 BTCUSDT at a price of 60,000.
```bash
python cli.py -s BTCUSDT -d SELL -t LIMIT -q 0.001 -p 60000
```

### 3. Place a STOP_MARKET Order (Bonus)
Places a stop-market order at a specific trigger price.
```bash
python cli.py -s BTCUSDT -d BUY -t STOP_MARKET -q 0.001 -p 55000
```

## Project Structure
- `bot/`: The core package.
  - `client.py`: Wrapper for the `python-binance` client.
  - `orders.py`: High-level order placement logic.
  - `validators.py`: Input validation functions.
  - `logging_config.py`: Centralized logging setup.
- `cli.py`: Command-line interface entry point.
- `trading_bot.log`: Log file generated at runtime.

## Assumptions
- The bot is designed specifically for **USDT-M Futures Testnet**.
- Prices and quantities must be provided in valid numeric formats.
- Symbols must follow the `[TICKER]USDT` format.

## Error Handling
- **Validation Errors**: Occur if inputs like `symbol` or `quantity` are malformed.
- **API Errors**: Occur if Binance returns an error (e.g., insufficient balance, invalid price).
- **Network Errors**: Handled gracefully with detailed logging.
