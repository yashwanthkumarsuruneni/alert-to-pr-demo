"""Order pricing. All amounts are in cents."""

COUPONS = {"WELCOME10": 10, "SUMMER25": 25}


class UnknownCouponError(ValueError):
    pass


def subtotal(order):
    return sum(item["price"] * item["quantity"] for item in order["items"])


def total(order):
    amount = subtotal(order)
    coupon = order.get("coupon")
    if not coupon:
        return amount
    if coupon not in COUPONS:
        raise UnknownCouponError("unknown coupon")
    discount = COUPONS[coupon]
    return amount - amount * discount // 100
