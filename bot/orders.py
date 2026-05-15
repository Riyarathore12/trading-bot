import logging

from bot.client import client
from bot.validators import validate_order

def place_order(symbol, side, order_type, quantity, price=None):

    try:
        validate_order(side, order_type, quantity, price)

        logging.info(f"Order Request: {symbol} {side} {order_type}")

        if order_type == "MARKET":

            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )

        else:

            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price,
                timeInForce='GTC'
            )

        logging.info(f"Order Response: {response}")

        return response

    except Exception as e:

        logging.error(str(e))

        return {"error": str(e)}