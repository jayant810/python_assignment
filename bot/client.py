import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from .logging_config import logger
from dotenv import load_dotenv

load_dotenv()

class BinanceFuturesClient:
    """Wrapper for Binance Futures Testnet Client."""
    
    def __init__(self, api_key=None, api_secret=None):
        """Initializes the Binance client using Testnet credentials."""
        self.api_key = api_key or os.getenv('BINANCE_API_KEY')
        self.api_secret = api_secret or os.getenv('BINANCE_API_SECRET')
        
        if not self.api_key or not self.api_secret:
            logger.error("API Key or Secret missing.")
            raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be provided in .env or arguments.")
            
        try:
            # Initialize the client specifically for testnet
            self.client = Client(self.api_key, self.api_secret, testnet=True)
            logger.info("Successfully initialized Binance Futures Testnet client.")
        except Exception as e:
            logger.error(f"Failed to initialize client: {str(e)}")
            raise

    def place_futures_order(self, **params):
        """Wrapper for placing orders with robust logging and error handling."""
        logger.info(f"Attempting to place order with params: {params}")
        try:
            # Use futures_create_order for USDT-M Futures
            response = self.client.futures_create_order(**params)
            logger.info(f"Order placed successfully: orderId={response.get('orderId')}, status={response.get('status')}")
            logger.debug(f"Full response: {response}")
            return response
        except BinanceAPIException as e:
            logger.error(f"Binance API Error: {e.status_code} {e.message}")
            raise
        except BinanceOrderException as e:
            logger.error(f"Binance Order Error: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Unexpected network or client error: {str(e)}")
            raise
