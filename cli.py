import click
import sys
from bot.client import BinanceFuturesClient
from bot.orders import place_order
from bot.logging_config import logger

@click.command()
@click.option('--symbol', '-s', required=True, help='Trading symbol (e.g. BTCUSDT).')
@click.option('--side', '-d', required=True, type=click.Choice(['BUY', 'SELL', 'buy', 'sell'], case_sensitive=False), help='Order side: BUY or SELL.')
@click.option('--type', '-t', 'order_type', required=True, type=click.Choice(['MARKET', 'LIMIT', 'STOP_MARKET'], case_sensitive=False), help='Order type: MARKET, LIMIT, or STOP_MARKET.')
@click.option('--quantity', '-q', required=True, help='Order quantity.')
@click.option('--price', '-p', help='Price for LIMIT / STOP_MARKET orders.')
def main(symbol, side, order_type, quantity, price):
    """
    Binance Futures Testnet Trading Bot CLI.
    Example: python cli.py -s BTCUSDT -d BUY -t MARKET -q 0.001
    """
    click.echo(click.style("🚀 Initializing Binance Bot...", fg='cyan'))
    
    try:
        # Initialize Client
        # It will automatically load BINANCE_API_KEY/SECRET from .env
        client = BinanceFuturesClient()
        
        click.echo(f"Submitting {order_type.upper()} {side.upper()} order for {symbol.upper()}...")
        
        # Place Order
        response = place_order(
            client=client,
            symbol=symbol,
            side=side,
            order_type=order_type.upper(),
            quantity=quantity,
            price=price,
            stop_price=price  # Use price as stop_price if STOP_MARKET
        )
        
        # Format Order Response
        order_id = response.get('orderId')
        status = response.get('status')
        executed_qty = response.get('executedQty', '0.0')
        avg_price = response.get('avgPrice', '0.0') or response.get('price', '0.0')
        
        click.echo(click.style("\n✅ Order Successful!", fg='green', bold=True))
        click.echo(f"Order ID:     {order_id}")
        click.echo(f"Status:       {status}")
        click.echo(f"Executed Qty: {executed_qty}")
        click.echo(f"Avg Price:    {avg_price}")
        
    except ValueError as e:
        click.echo(click.style(f"\n❌ Validation Error: {str(e)}", fg='yellow'))
        sys.exit(1)
    except Exception as e:
        click.echo(click.style(f"\n❌ Execution Error: {str(e)}", fg='red'))
        sys.exit(1)

if __name__ == '__main__':
    main()
