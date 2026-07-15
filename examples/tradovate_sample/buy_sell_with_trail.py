"""Buy/Sell with Trailing Stop Loss on Tradovate.

Demonstrates configuring the full trailing stop system on Tradovate:
- trail: Enables trailing stops
- trail_trigger: Arms trailing after target profit
- trail_stop: Distance to trail behind price
- trail_freq: Step size between stop updates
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

    # Send a Buy order with a trailing stop loss
    # Initial stop loss at 12 points below entry.
    # Trailing arms after +15 points profit, trailing 8 points behind price,
    # updating every time price moves in favor by 2 points.
    print("Sending Buy with trailing stop...")
    buy_trail = client.buy(
        symbol=symbol,
        quantity=1,
        dollar_sl=12.0,       # Initial stop loss
        trail=1,              # Enable trailing stop
        trail_trigger=15.0,   # Profit points required to arm
        trail_stop=8.0,       # Trailing offset in points
        trail_freq=2.0,       # Step interval in points
    )
    print(f"Trailing Stop Response: {buy_trail}\n")


if __name__ == "__main__":
    main()
