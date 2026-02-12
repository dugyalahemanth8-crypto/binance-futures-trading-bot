import logging
import argparse
from bot.logging_config import setup_logging
from bot.client import get_client
from bot.orders import place_market_order, place_limit_order
from bot.validators import validate_quantity, validate_price


def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    # ✅ Validation
    try:
        validate_quantity(args.quantity)
        validate_price(args.price)
    except ValueError as e:
        print("Validation Error:", str(e))
        logging.error(f"Validation Error: {str(e)}")
        return

    logging.info(
        f"Order Request: symbol={args.symbol}, side={args.side}, "
        f"type={args.type}, quantity={args.quantity}, price={args.price}"
    )

    client = get_client()

    print("\nOrder Request Summary")
    print("----------------------")
    print(f"Symbol: {args.symbol}")
    print(f"Side: {args.side}")
    print(f"Type: {args.type}")
    print(f"Quantity: {args.quantity}")

    if args.type == "LIMIT":
        print(f"Price: {args.price}")

    # ✅ Order Execution
    if args.type == "MARKET":
        order = place_market_order(client, args.symbol, args.side, args.quantity)

    elif args.type == "LIMIT":
        if args.price is None:
            print("Price is required for LIMIT orders.")
            logging.error("LIMIT order attempted without price.")
            return
        order = place_limit_order(client, args.symbol, args.side, args.quantity, args.price)

    # ✅ Response Handling
    if order:
        logging.info(f"Order Response: {order}")

        print("\nOrder Response")
        print("----------------------")
        print("Order ID:", order.get("orderId"))
        print("Status:", order.get("status"))
        print("Executed Quantity:", order.get("executedQty"))
        print("Average Price:", order.get("avgPrice"))
        print("\nOrder placed successfully!")
    else:
        logging.error("Order failed.")
        print("\nOrder failed.")


if __name__ == "__main__":
    main()
