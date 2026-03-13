import logging
from .client import get_client

def place_order(symbol, side, order_type, quantity, price=None):

    client = get_client()

    try:

        order = client.create_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        logging.info(f"Order placed: {order}")

        return order

    except Exception as e:

        logging.error(f"Error placing order: {e}")
        return None