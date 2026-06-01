"""
validators.py - Validates user input before sending to the API.
"""


VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]


def validate_side(side: str) -> str:
    side = side.upper()
    if side not in VALID_SIDES:
        raise ValueError(f"Invalid side '{side}'. Must be one of: {VALID_SIDES}")
    return side


def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(f"Invalid order type '{order_type}'. Must be one of: {VALID_ORDER_TYPES}")
    return order_type


def validate_quantity(quantity: str) -> float:
    try:
        qty = float(quantity)
    except ValueError:
        raise ValueError(f"Quantity must be a number. Got: '{quantity}'")
    
    if qty <= 0:
        raise ValueError(f"Quantity must be greater than 0. Got: {qty}")
    
    return qty


def validate_price(price: str) -> float:
    try:
        p = float(price)
    except ValueError:
        raise ValueError(f"Price must be a number. Got: '{price}'")
    
    if p <= 0:
        raise ValueError(f"Price must be greater than 0. Got: {p}")
    
    return p


def validate_symbol(symbol: str) -> str:
    symbol = symbol.upper().strip()
    if not symbol:
        raise ValueError("Symbol cannot be empty.")
    # Basic check - symbol should be alphanumeric
    if not symbol.isalnum():
        raise ValueError(f"Symbol should only contain letters and numbers. Got: '{symbol}'")
    return symbol
