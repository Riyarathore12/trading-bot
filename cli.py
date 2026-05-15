import argparse

from bot.orders import place_order
import bot.logging_config

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", type=float, required=True)
parser.add_argument("--price", type=float)

args = parser.parse_args()

response = place_order(
    symbol=args.symbol,
    side=args.side,
    order_type=args.type,
    quantity=args.quantity,
    price=args.price
)

print("\n===== ORDER RESPONSE =====")

if "error" in response:

    print("Order Failed")
    print(response["error"])

else:

    print(f"Order ID: {response.get('orderId')}")
    print(f"Status: {response.get('status')}")
    print(f"Executed Qty: {response.get('executedQty')}")