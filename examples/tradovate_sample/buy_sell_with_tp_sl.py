"""Buy/Sell with Take Profit (TP) and Stop Loss (SL) on Tradovate.

Demonstrates attaching protective bracket exits to an entry order using:
1. Point-distance from entry (dollar_tp / dollar_sl)
2. Exact price levels (tp / sl)
"""

import os
import sys
from pickmytrade import PickMyTradeClient, Broker, OrderType


def main() -> None:
    token = os.getenv("PICKMYTRADE_TOKEN")
    if not token:
        print("Error: Please set the PICKMYTRADE_TOKEN environment variable.")
        sys.exit(1)

    client = PickMyTradeClient(
        token=token,
        broker=Broker.TRADOVATE,
        account_id="DEMO12345",
    )

    symbol = "NQ"

    # Option A: Point distance from entry
    print("Sending Buy with 10-point SL and 20-point TP...")
    buy_dist = client.buy(
        symbol=symbol,
        quantity=1,
        dollar_sl=10.0,  # stop loss sits 10 points below entry
        dollar_tp=20.0,  # take profit sits 20 points above entry
    )
    print(f"Distance TP/SL Response: {buy_dist}\n")

    # Option B: Exact price levels
    print("Sending Limit Buy with exact SL/TP prices...")
    buy_price = client.buy(
        symbol=symbol,
        quantity=1,
        price=19950.00,
        order_type=OrderType.LIMIT.value,
        sl=19940.00,  # exact SL price level
        tp=19970.00,  # exact TP price level
    )
    print(f"Price TP/SL Response: {buy_price}\n")


if __name__ == "__main__":
    main()
