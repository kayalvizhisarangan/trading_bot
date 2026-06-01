"""
cli.py - Command-line interface for the Binance Futures Testnet Trading Bot.

Usage examples:
  python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
  python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000
"""

import argparse
import os
from dotenv import load_dotenv

from bot.client import BinanceClient
from bot.orders import place_order, print_order_response
from bot.validators import validate_symbol, validate_side, validate_order_type, validate_quantity, validate_price
from bot.logging_config import setup_logger

logger = setup_logger()


def parse_args():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot",
        formatter_class=argparse.RawTextHelpFormatter,
        epilog="""
Examples:
  Market BUY:
    python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

  Limit SELL:
    python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 50000
        """
    )
    parser.add_argument("--symbol",   required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side",     required=True, help="BUY or SELL")
    parser.add_argument("--type",     required=True, dest="order_type", help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Amount to trade, e.g. 0.001")
    parser.add_argument("--price",    required=False, help="Limit price (required for LIMIT orders)")
    return parser.parse_args()


def main():
    # Load .env file for API keys
    load_dotenv()
    API_KEY = os.getenv("BINANCE_API_KEY")
    API_SECRET = os.getenv("BINANCE_API_SECRET")

    if not API_KEY or not API_SECRET:
        print("ERROR: API keys not found.")
        print("Please create a .env file with BINANCE_API_KEY and BINANCE_API_SECRET.")
        logger.error("Missing API keys in environment variables.")
        return

    args = parse_args()

    # --- Validate inputs ---
    try:
        symbol     = validate_symbol(args.symbol)
        side       = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity   = validate_quantity(args.quantity)
        price      = None

        if order_type == "LIMIT":
            if not args.price:
                raise ValueError("--price is required when order type is LIMIT.")
            price = validate_price(args.price)

        if order_type == "MARKET" and args.price:
            print("Note: --price is ignored for MARKET orders.")

    except ValueError as e:
        print(f"\nInput Error: {e}")
        logger.error(f"Input validation failed: {e}")
        return

    # --- Place the order ---
    try:
        client = BinanceClient(API_KEY, API_SECRET)
        response = place_order(client, symbol, side, order_type, quantity, price)
        print_order_response(response)
        print("\n✓ Order placed successfully!")
        logger.info(f"Order placed successfully | orderId={response.get('orderId')} | status={response.get('status')}")

    except Exception as e:
        print(f"\n✗ Order failed: {e}")
        logger.error(f"Order failed: {e}")


if __name__ == "__main__":
    main()
