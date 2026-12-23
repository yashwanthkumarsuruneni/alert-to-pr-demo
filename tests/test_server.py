from orders.server import route


def test_health():
    assert route("/healthz") == (200, {"status": "ok"})


def test_get_orders():
    assert route("/orders") == (200, {"orders": ["1001", "1002", "1003"]})


def test_get_coupons():
    assert route("/coupons") == (200, {"coupons": ["SUMMER25", "WELCOME10"]})


def test_order_total():
    assert route("/orders/1001/total") == (200, {"order": "1001", "total": 4500})


def test_unknown_order_and_path():
    assert route("/orders/9999/total")[0] == 404
    assert route("/nope")[0] == 404
