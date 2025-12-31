import argparse
import logging
from market_orders import market_order
from limit_orders import limit_order
from advanced_orders import advanced_order_menu

# logging setup
logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def print_header():
    print("\n" + "=" * 50)
    print("        BINANCE FUTURES ORDER BOT (CLI)")
    print("=" * 50 + "\n")

def main():
    print_header()

    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--type", required=True,
                        help="Order type: market / limit / advanced")

    parser.add_argument("--symbol", required=True,
                        help="Trading pair e.g. BTCUSDT")

    parser.add_argument("--side", required=True,
                        help="BUY or SELL")

    parser.add_argument("--qty", type=float,
                        help="Order quantity")

    parser.add_argument("--price", type=float,
                        help="Limit price (required for limit order)")

    args = parser.parse_args()

    try:
        # MARKET ORDER
        if args.type.lower() == "market":
            if not args.qty or args.qty <= 0:
                raise ValueError("Quantity must be greater than zero")

            market_order(args.symbol, args.side, args.qty)
            logging.info(f"Market order executed {args.side} {args.symbol}")

        # LIMIT ORDER
        elif args.type.lower() == "limit":
            if not args.qty or args.qty <= 0:
                raise ValueError("Quantity must be greater than zero")

            if not args.price or args.price <= 0:
                raise ValueError("Valid price is required for limit order")

            limit_order(args.symbol, args.side, args.qty, args.price)
            logging.info(f"Limit order placed {args.side} {args.symbol}")

        # ADVANCED ORDERS
        elif args.type.lower() == "advanced":
            advanced_order_menu()

        else:
            print("❌ Invalid order type")
            print("Use: market / limit / advanced")

    except Exception as e:
        print("\n❌ ERROR OCCURRED")
        print("-" * 40)
        print(str(e))
        print("-" * 40)
        logging.error(str(e))


if __name__ == "__main__":
    main()
