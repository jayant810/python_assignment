from .client import BinanceFuturesClient
from .validators import (
    validate_symbol, validate_side, validate_order_type,
    validate_quantity, validate_price
)
from .logging_config import logger

def place_order(
    client: BinanceFuturesClient,
    symbol: str,
    side: str,
    order_type: str,
    quantity: str,
    price: str = None,
    stop_price: str = None
):
    """
    Validates and places an order on Binance Futures Testnet.
    Handles MARKET, LIMIT, and STOP_MARKET.
    """
    try:
        # Validate inputs
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        qty = validate_quantity(quantity)
        
        # Build common parameters
        params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': qty
        }
        
        # Handle specific order types
        if order_type == 'LIMIT':
            limit_price = validate_price(price, order_type)
            params['price'] = limit_price
            params['timeInForce'] = 'GTC'  # Good till cancelled
            
        elif order_type == 'STOP_MARKET':
            # STOP_MARKET requires stopPrice
            s_price = validate_price(stop_price or price, order_type)
            params['stopPrice'] = s_price
            
        # Call API via client
        response = client.place_futures_order(**params)
        return response

    except ValueError as e:
        logger.error(f"Input Validation Error: {str(e)}")
        raise
    except Exception as e:
        # Higher level errors already logged in client, just re-raise
        raise
