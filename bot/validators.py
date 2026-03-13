import re
from .logging_config import logger

def validate_symbol(symbol: str):
    """Checks if the symbol is a valid format (e.g., BTCUSDT)."""
    if not re.match(r'^[A-Z0-9]{3,12}USDT$', symbol.upper()):
        raise ValueError(f"Invalid symbol: '{symbol}'. Must be like 'BTCUSDT'.")
    return symbol.upper()

def validate_side(side: str):
    """Checks if the side is BUY or SELL."""
    side = side.upper()
    if side not in ['BUY', 'SELL']:
        raise ValueError(f"Invalid side: '{side}'. Must be 'BUY' or 'SELL'.")
    return side

def validate_order_type(order_type: str):
    """Checks if the order type is MARKET, LIMIT or STOP_MARKET."""
    order_type = order_type.upper()
    valid_types = ['MARKET', 'LIMIT', 'STOP_MARKET']
    if order_type not in valid_types:
        raise ValueError(f"Invalid order type: '{order_type}'. Must be one of {valid_types}.")
    return order_type

def validate_quantity(quantity: str):
    """Ensures quantity is a positive number."""
    try:
        val = float(quantity)
        if val <= 0:
            raise ValueError("Quantity must be greater than zero.")
        return val
    except ValueError as e:
        if "greater than zero" in str(e):
            raise
        raise ValueError(f"Invalid quantity: '{quantity}'. Must be a number.")

def validate_price(price: str, order_type: str):
    """Price is required for LIMIT orders and must be positive."""
    if order_type == 'LIMIT' or order_type == 'STOP_MARKET':
        if not price:
            raise ValueError(f"Price is required for {order_type} orders.")
        try:
            val = float(price)
            if val <= 0:
                raise ValueError("Price must be greater than zero.")
            return val
        except ValueError as e:
            if "greater than zero" in str(e):
                raise
            raise ValueError(f"Invalid price: '{price}'. Must be a number.")
    return None
