"""Sample orders. A real service would read these from a database."""

ORDERS = {
    "1001": {
        "coupon": "WELCOME10",
        "items": [{"name": "keyboard", "price": 5000, "quantity": 1}],
    },
    "1002": {
        "coupon": None,
        "items": [{"name": "mouse", "price": 2500, "quantity": 2}],
    },
    "1003": {
        "coupon": "SUMMER25",
        "items": [
            {"name": "monitor", "price": 20000, "quantity": 1},
            {"name": "cable", "price": 1000, "quantity": 4},
        ],
    },
}
