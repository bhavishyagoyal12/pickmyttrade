"""Tradovate Operations Example.

This script demonstrates how to perform common trading operations on Tradovate
using the PickMyTrade SDK:
1. Normal Buy/Sell (Market and Limit orders)
2. Orders with Take Profit (TP) and Stop Loss (SL)
3. Orders with Breakeven trigger
4. Orders with Trailing Stop parameters
"""

import os
import sys
from pickmytrade import PickMyTradeClient, Broker, OrderType


def main() -> None:
    # 1. Retrieve the token from environment variables
    token = os.getenv("PICKMYTRADE_TOKEN")
    if not token:
        print("Error: Please set the PICKMYTRADE_TOKEN environment variable.")
        sys.exit(1)

    # 2. Initialize the client for Tradovate
    # Tradovate defaults to the recommended api.pickmytrade.trade endpoint.
    client = PickMyTradeClient(
        token=token,
        broker=Broker.TRADOVATE,
        account_id="DEMO12345",  # Replace with your Tradovate account name
    )

    symbol = "NQ"

    print("--- 1. Normal Buy and Sell ---")
    # Market Buy 1 contract of NQ
    print("Sending Market Buy...")
    buy_mkt = client.buy(symbol=symbol, quantity=1, order_type=OrderType.MARKET.value)
    print(f"Market Buy Response: {buy_mkt}\n")

    # Limit Sell 1 contract of NQ at price 20000
    print("Sending Limit Sell...")
    sell_lmt = client.sell(symbol=symbol, quantity=1, price=20000.00, order_type=OrderType.LIMIT.value)
    print(f"Limit Sell Response: {sell_lmt}\n")


    print("--- 2. Buy/Sell with TP and SL ---")
    # Option A: Distance in points from entry price (using dollar_tp / dollar_sl)
    print("Sending Buy with 10-point SL and 20-point TP...")
    buy_tp_sl_distance = client.buy(
        symbol=symbol,
        quantity=1,
        dollar_sl=10.0,  # Stop Loss sits 10 points below entry
        dollar_tp=20.0,  # Take Profit sits 20 points above entry
    )
    print(f"Distance TP/SL Response: {buy_tp_sl_distance}\n")

    # Option B: Exact price levels (using tp / sl)
    print("Sending Buy with exact SL/TP prices...")
    buy_tp_sl_price = client.buy(
        symbol=symbol,
        quantity=1,
        price=19950.00,
        order_type=OrderType.LIMIT.value,
        sl=19940.00,  # Exact SL price level
        tp=19970.00,  # Exact TP price level
    )
    print(f"Price TP/SL Response: {buy_tp_sl_price}\n")


    print("--- 3. Order with Breakeven Trigger ---")
    # Move SL to entry price once the trade hits +5 points of profit
    print("Sending Buy with breakeven trigger...")
    buy_breakeven = client.buy(
        symbol=symbol,
        quantity=1,
        dollar_sl=10.0,  # 10-point stop loss
        breakeven=5.0,   # Move SL to entry (break-even) after +5 points profit
    )
    print(f"Breakeven Response: {buy_breakeven}\n")


    print("--- 4. Order with Trailing Stop ---")
    # Trailing Stop system on Tradovate:
    # - trail=1: Enables trailing stop
    # - trail_trigger=15: Arms trailing after price gains 15 points
    # - trail_stop=8: Trailing stop trails 8 points behind price
    # - trail_freq=2: Stop level updates each time price moves 2 points in favor
    print("Sending Buy with trailing stop...")
    buy_trailing = client.buy(
        symbol=symbol,
        quantity=1,
        dollar_sl=12.0,       # Initial protective stop loss
        trail=1,              # Enable trailing stop
        trail_trigger=15.0,   # Profit required to arm trailing
        trail_stop=8.0,       # Trailing distance in points
        trail_freq=2.0,       # Minimum movement required to step trailing stop
    )
    print(f"Trailing Stop Response: {buy_trailing}\n")


if __name__ == "__main__":
    main()
