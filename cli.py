import argparse
from bot.orders import place_order
from bot.validators import validate_side, validate_type
from bot.logging_config import setup_logging


def main():

    setup_logging()

    parser = argparse.ArgumentParser(description="Trading Bot CLI")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price")

    args = parser.parse_args()

    validate_side(args.side)
    validate_type(args.type)

    print("\nOrder Request Summary")
    print("---------------------")
    print("Symbol:", args.symbol)
    print("Side:", args.side)
    print("Type:", args.type)
    print("Quantity:", args.quantity)
    print("Price:", args.price)

    order = place_order(
        args.symbol,
        args.side,
        args.type,
        args.quantity,
        args.price
    )

    if order:

        print("\nOrder Response")
        print("----------------")
        print("Order ID:", order["orderId"])
        print("Status:", order["status"])
        print("Executed Qty:", order["executedQty"])
        print("Average Price:", order["avgPrice"])

    else:

        print("Order Failed")


if __name__ == "__main__":
    main()