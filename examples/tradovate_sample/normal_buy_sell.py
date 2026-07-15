"""Normal Buy/Sell operations on Tradovate.

Demonstrates simple market and limit entries without protective bracket orders.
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

    # 1. Market Buy 1 NQ contract
    print("Sending Market Buy...")
    buy_mkt = client.buy(symbol=symbol, quantity=1, order_type=OrderType.MARKET.value)
    print(f"Market Buy Response: {buy_mkt}\n")

    # 2. Limit Sell 1 NQ contract at price 20000
    print("Sending Limit Sell...")
    sell_lmt = client.sell(symbol=symbol, quantity=1, price=20000.00, order_type=OrderType.LIMIT.value)
    print(f"Limit Sell Response: {sell_lmt}\n")


if __name__ == "__main__":
    main()
