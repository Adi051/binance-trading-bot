import click
from bot.orders import place_order
from bot.validators import *
from bot.logging_config import setup_logger

setup_logger()

@click.command()
@click.option('--symbol', required=True)
@click.option('--side', required=True)
@click.option('--order_type', required=True)
@click.option('--quantity', required=True)
@click.option('--price', default=None)

def main(symbol, side, order_type, quantity, price):
    try:
        validate_side(side)
        validate_order_type(order_type)
        validate_quantity(quantity)
        validate_price(price, order_type)

        print("\n Order Summary:")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        print(f"Price: {price}")

        order = place_order(symbol, side, order_type, quantity, price)

        print("\n Order Placed Successfully!")
        print(f"Order ID: {order.get('orderId')}")
        print(f"Status: {order.get('status')}")
        print(f"Executed Qty: {order.get('executedQty')}")

    except Exception as e:
        print(f"\n Error: {str(e)}")

if __name__ == "__main__":
    main()