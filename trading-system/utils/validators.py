from models.enums import OrderStyle

def validate_order(quantity, orderStyle, price):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")
    if orderStyle == OrderStyle.LIMIT and price is None:
        raise ValueError("Price is mandatory for LIMIT orders")
