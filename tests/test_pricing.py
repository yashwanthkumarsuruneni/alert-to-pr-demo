import pytest
from orders import pricing


def order(coupon):
    return {"coupon": coupon, "items": [{"name": "keyboard", "price": 5000, "quantity": 2}]}


def test_subtotal():
    assert pricing.subtotal(order("WELCOME10")) == 10000


def test_total_applies_coupon():
    assert pricing.total(order("WELCOME10")) == 9000
    assert pricing.total(order("SUMMER25")) == 7500


def test_total_no_coupon():
    assert pricing.total(order(None)) == 10000
    assert pricing.total(order("")) == 10000


def test_total_missing_coupon():
    order_without_coupon_key = {"items": [{"name": "keyboard", "price": 5000, "quantity": 2}]}
    assert pricing.total(order_without_coupon_key) == 10000


def test_total_unknown_coupon():
    with pytest.raises(pricing.UnknownCouponError):
        pricing.total(order("FAKECOUPON"))
