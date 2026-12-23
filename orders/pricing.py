"""Order pricing. All amounts are in cents."""

COUPONS = {"WELCOME10": 10, "SUMMER25": 25}


def subtotal(order):
    return sum(item["price"] * item["quantity"] for item in order["items"])


def total(order):
    amount = subtotal(order)
    discount = COUPONS.get(order.get("coupon"), 0)
    return amount - amount * discount // 100
