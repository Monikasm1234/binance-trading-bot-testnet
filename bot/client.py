import random

class FakeBinanceClient:

    def create_order(self, symbol, side, order_type, quantity, price=None):

        order_id = random.randint(100000, 999999)

        response = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "orderId": order_id,
            "status": "FILLED" if order_type == "MARKET" else "NEW",
            "executedQty": quantity,
            "avgPrice": price if price else "market price"
        }

        return response


def get_client():
    return FakeBinanceClient()