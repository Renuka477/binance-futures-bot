
import logging


def limit_order(symbol, side, quantity, price):
    print("----------------------------------------------")
    print("LIMIT ORDER EXECUTION")
    print("----------------------------------------------")
    print(f"Symbol      : {symbol}")
    print(f"Side        : {side}")
    print(f"Quantity    : {quantity}")
    print(f"Limit Price : {price}")
    print("\n✔ Limit order placed successfully")
    print("Order Status : OPEN")
    print("----------------------------------------------")

    logging.info(
        f"Limit Order | {side} | {symbol} | Qty:{quantity} | Price:{price}"
    )
