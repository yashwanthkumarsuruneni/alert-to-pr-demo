"""Orders API: GET /healthz and GET /orders/<id>/total."""

import json
import os
import re
import sys
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from orders import pricing, store

TOTAL_PATH = re.compile(r"/orders/([0-9]+)/total")


def log(severity, message, **fields):
    """One JSON object per line, which Cloud Logging parses into fields."""
    print(json.dumps({"severity": severity, "message": message, **fields}), file=sys.stdout, flush=True)


def route(path):
    """Returns (status, body) for a GET request."""
    if path == "/healthz":
        return 200, {"status": "ok"}
    if path == "/orders":
        return 200, {"orders": sorted(store.ORDERS.keys())}
    if path == "/coupons":
        return 200, {"coupons": sorted(pricing.COUPONS.keys())}
    match = TOTAL_PATH.fullmatch(path)
    if not match:
        return 404, {"error": "not found"}
    order_id = match.group(1)
    order = store.ORDERS.get(order_id)
    if order is None:
        return 404, {"error": "order not found"}
    return 200, {"order": order_id, "total": pricing.total(order)}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            status, body = route(self.path)
        except Exception:
            # The stack trace is what an on-call engineer, or an agent, works from.
            log("ERROR", traceback.format_exc(), event="request_failed", path=self.path, status=500)
            status, body = 500, {"error": "internal error"}
        payload = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, *args):
        pass  # errors are logged above; access logs would only add noise


def main():
    port = int(os.environ.get("PORT", "8080"))
    log("INFO", f"orders-api listening on {port}")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
