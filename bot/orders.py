"""
orders.py - Order placement logic.
Acts as a layer between the CLI and the API client.
"""

from bot.client import BinanceClient
from bot.logging_config import setup_logger

logger = setup_logger()


def place_order(client: BinanceClient, symbol: str, side: str,
                order_type: str, quantity: float, price: float = None) -> dict:
    """
    Places an order and returns the result.
    Logs the order request summary before sending.
    """

    # Print and log the order summary before placing
    summary_lines = [
        "---- Order Summary ----",
        f"  Symbol     : {symbol}",
        f"  Side       : {side}",
        f"  Order Type : {order_type}",
        f"  Quantity   : {quantity}",
    ]
    if price:
        summary_lines.append(f"  Price      : {price}")
    summary_lines.append("-----------------------")

    summary = "\n".join(summary_lines)
    print(summary)
    logger.info(f"Placing order | {symbol} | {side} | {order_type} | qty={quantity}" +
                (f" | price={price}" if price else ""))

    # Place the order via the client
    response = client.place_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price
    )

    return response


def print_order_response(response: dict):
    """Nicely prints the key details from the order response."""
    print("\n---- Order Response ----")
    print(f"  Order ID     : {response.get('orderId', 'N/A')}")
    print(f"  Symbol       : {response.get('symbol', 'N/A')}")
    print(f"  Status       : {response.get('status', 'N/A')}")
    print(f"  Side         : {response.get('side', 'N/A')}")
    print(f"  Type         : {response.get('type', 'N/A')}")
    print(f"  Orig Qty     : {response.get('origQty', 'N/A')}")
    print(f"  Executed Qty : {response.get('executedQty', 'N/A')}")
    avg_price = response.get('avgPrice', '0')
    if avg_price and float(avg_price) > 0:
        print(f"  Avg Price    : {avg_price}")
    print("------------------------")
