from orders.server import route


def test_health():
    assert route("/healthz") == (200, {"status": "ok"})


def test_order_total():
    assert route("/orders/1001/total") == (200, {"order": "1001", "total": 4500})
    assert route("/orders/1002/total") == (200, {"order": "1002", "total": 5000})



def test_unknown_order_and_path():
    assert route("/orders/9999/total")[0] == 404
    assert route("/nope")[0] == 404
