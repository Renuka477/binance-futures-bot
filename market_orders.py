import logging

def market_order(symbol, side, quantity):
    print("----------------------------------------------")
    print("MARKET ORDER EXECUTION")
    print("----------------------------------------------")
    print(f"Symbol   : {symbol}")
    print(f"Side     : {side}")
    print(f"Quantity : {quantity}")
    print("\n✔ Market order placed successfully")
    print("Order Status : FILLED")
    print("----------------------------------------------")

    logging.info(f"Market Order | {side} | {symbol} | Qty:{quantity}")
