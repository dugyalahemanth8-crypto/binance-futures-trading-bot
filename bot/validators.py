def validate_quantity(quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")


def validate_price(price):
    if price is not None and price <= 0:
        raise ValueError("Price must be greater than 0")
