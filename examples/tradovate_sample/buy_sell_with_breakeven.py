"""Buy/Sell with Breakeven trigger on Tradovate.

Demonstrates configuring the client to pull the Stop Loss to the entry price
once the trade gains a specific amount of profit.
"""

import os
import sys
from pickmytrade import PickMyTradeClient, Broker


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

    # Send a Buy order with a 10-point protective stop loss.
    # Pull stop loss to entry price (break-even) after hitting +5 points profit.
    print("Sending Buy with breakeven trigger...")
    buy_be = client.buy(
        symbol=symbol,
        quantity=1,
        dollar_sl=10.0,  # 10-point initial stop
        breakeven=5.0,   # Move to break-even after +5 points profit
    )
    print(f"Breakeven Response: {buy_be}\n")


if __name__ == "__main__":
    main()
