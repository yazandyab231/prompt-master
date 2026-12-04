"""A small fake Binance Spot exchange for tests.

It checks HMAC signatures and the API key exactly the way Binance's docs
describe, keeps balances, fills MARKET orders at a fixed price with a 0.1%
fee, and holds STOP_LOSS orders as open orders that lock the coins.
Filters come from a real exchangeInfo response saved in fixtures/.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import threading
import time
import urllib.parse
from decimal import Decimal
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

FIXTURES = Path(__file__).parent / "fixtures"


class FakeBinance:
    def __init__(self, api_key="k" * 64, secret="s" * 64, prices=None, balances=None):
        self.api_key, self.secret = api_key, secret
        self.prices = {k: Decimal(v) for k, v in (prices or {"BTCUSDT": "50000", "ETHUSDT": "1500",
                                                             "SOLUSDT": "60"}).items()}
        self.balances = {k: Decimal(v) for k, v in (balances or {"USDT": "1000"}).items()}
        self.locked = {}
        self.open = {}
        self.trades = []
        self.orders_seen = []
        self.next_id = 1
        self.fail_stop = 0           # how many stop orders to reject
        self.restrictions = {"ipRestrict": True, "enableWithdrawals": False, "enableReading": True}
        self.info = json.loads((FIXTURES / "exchangeInfo.json").read_text())
        self.lock = threading.Lock()
        self.server = ThreadingHTTPServer(("127.0.0.1", 0), self._handler())
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def stop(self):
        self.server.shutdown()

    # -- helpers --
    def bal(self, a):
        return self.balances.get(a, Decimal(0))

    def _handler(self):
        fake = self

        class H(BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def _send(self, status, obj):
                body = json.dumps(obj).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def _handle(self, method):
                url = urllib.parse.urlsplit(self.path)
                raw = url.query
                params = dict(urllib.parse.parse_qsl(raw))
                try:
                    with fake.lock:
                        status, obj = fake.route(method, url.path, params, raw, self.headers)
                except Exception as e:  # pragma: no cover - shows up as a test failure
                    status, obj = 500, {"code": -1000, "msg": repr(e)}
                self._send(status, obj)

            def do_GET(self):
                self._handle("GET")

            def do_POST(self):
                self._handle("POST")

            def do_DELETE(self):
                self._handle("DELETE")

        return H

    def check_signed(self, raw, headers):
        if headers.get("X-MBX-APIKEY") != self.api_key:
            return (401, {"code": -2015, "msg": "Invalid API-key, IP, or permissions for action."})
        if "&signature=" not in raw:
            return (400, {"code": -1102, "msg": "Mandatory parameter 'signature' was not sent."})
        payload, sig = raw.rsplit("&signature=", 1)
        want = hmac.new(self.secret.encode(), payload.encode(), hashlib.sha256).hexdigest()
        if sig != want:
            return (400, {"code": -1022, "msg": "Signature for this request is not valid."})
        params = dict(urllib.parse.parse_qsl(payload))
        ts = int(params["timestamp"])
        if abs(ts - int(time.time() * 1000)) > int(params.get("recvWindow", 5000)):
            return (400, {"code": -1021, "msg": "Timestamp outside recvWindow."})
        return None

    def symbol(self, s):
        for x in self.info["symbols"]:
            if x["symbol"] == s:
                return x
        return None

    def route(self, method, path, p, raw, headers):
        if path == "/api/v3/ping":
            return 200, {}
        if path == "/api/v3/time":
            return 200, {"serverTime": int(time.time() * 1000)}
        if path == "/api/v3/exchangeInfo":
            s = self.symbol(p.get("symbol"))
            return (200, {"symbols": [s]}) if s else (400, {"code": -1121, "msg": "Invalid symbol."})
        if path == "/api/v3/ticker/price":
            return 200, {"symbol": p["symbol"], "price": str(self.prices[p["symbol"]])}
        if path == "/api/v3/ticker/24hr":
            t = json.loads((FIXTURES / "btc_24hr.json").read_text())
            return 200, dict(t, symbol=p["symbol"], lastPrice=str(self.prices[p["symbol"]]))
        if path == "/api/v3/klines":
            name = "btc_daily.json" if p.get("interval") == "1d" else "btc_week.json"
            return 200, json.loads((FIXTURES / name).read_text())

        err = self.check_signed(raw, headers)
        if err:
            return err
        if path == "/api/v3/account":
            assets = set(self.balances) | set(self.locked)
            return 200, {"canTrade": True, "balances": [
                {"asset": a, "free": str(self.bal(a)), "locked": str(self.locked.get(a, Decimal(0)))}
                for a in sorted(assets)]}
        if path == "/sapi/v1/account/apiRestrictions":
            return 200, self.restrictions
        if path == "/api/v3/openOrders":
            return 200, [o for o in self.open.values() if o["symbol"] == p["symbol"]]
        if path == "/api/v3/myTrades":
            out = [t for t in self.trades if t["symbol"] == p["symbol"] and t["id"] >= int(p.get("fromId", 0))]
            return 200, out[: int(p.get("limit", 500))]
        if path == "/api/v3/order" and method == "DELETE":
            o = self.open.pop(int(p["orderId"]), None)
            if not o:
                return 400, {"code": -2011, "msg": "Unknown order sent."}
            coin = o["symbol"].replace("USDT", "")
            q = Decimal(o["origQty"])
            self.locked[coin] -= q
            self.balances[coin] = self.bal(coin) + q
            return 200, dict(o, status="CANCELED")
        if path == "/api/v3/order" and method == "POST":
            return self.new_order(p)
        return 404, {"code": -1, "msg": f"no route {method} {path}"}

    def new_order(self, p):
        self.orders_seen.append(dict(p))
        sym, side, typ = p["symbol"], p["side"], p["type"]
        coin = sym.replace("USDT", "")
        price = self.prices[sym]
        info = self.symbol(sym)
        if typ not in info["orderTypes"]:
            return 400, {"code": -2010, "msg": "Unsupported order combination"}
        oid = self.next_id
        self.next_id += 1
        if typ == "MARKET":
            if side == "BUY":
                spend = Decimal(p["quoteOrderQty"])
                if self.bal("USDT") < spend:
                    return 400, {"code": -2010, "msg": "Account has insufficient balance for requested action."}
                qty = (spend / price).quantize(Decimal("0.00001"))
                quote = qty * price
                fee = qty * Decimal("0.001")
                self.balances["USDT"] = self.bal("USDT") - quote
                self.balances[coin] = self.bal(coin) + qty - fee
            else:
                qty = Decimal(p["quantity"])
                if self.bal(coin) < qty:
                    return 400, {"code": -2010, "msg": "Account has insufficient balance for requested action."}
                quote = qty * price
                fee = quote * Decimal("0.001")
                self.balances[coin] = self.bal(coin) - qty
                self.balances["USDT"] = self.bal("USDT") + quote - fee
            fee_asset = coin if side == "BUY" else "USDT"
            tid = len(self.trades) + 1
            self.trades.append({"symbol": sym, "id": tid, "orderId": oid, "price": str(price), "qty": str(qty),
                                "quoteQty": str(quote), "commission": str(fee), "commissionAsset": fee_asset,
                                "time": int(time.time() * 1000), "isBuyer": side == "BUY"})
            return 200, {"symbol": sym, "orderId": oid, "clientOrderId": p.get("newClientOrderId"),
                         "transactTime": int(time.time() * 1000), "executedQty": str(qty),
                         "cummulativeQuoteQty": str(quote), "status": "FILLED", "type": "MARKET", "side": side,
                         "fills": [{"price": str(price), "qty": str(qty), "commission": str(fee),
                                    "commissionAsset": fee_asset, "tradeId": tid}]}
        if typ in ("STOP_LOSS", "STOP_LOSS_LIMIT"):
            if self.fail_stop > 0:
                self.fail_stop -= 1
                return 400, {"code": -2010, "msg": "Order would trigger immediately."}
            qty = Decimal(p["quantity"])
            step = Decimal(next(f for f in info["filters"] if f["filterType"] == "LOT_SIZE")["stepSize"])
            if (qty / step) != (qty / step).to_integral_value():
                return 400, {"code": -1013, "msg": "Filter failure: LOT_SIZE"}
            if Decimal(p["stopPrice"]) >= price:
                return 400, {"code": -2010, "msg": "Order would trigger immediately."}
            if self.bal(coin) < qty:
                return 400, {"code": -2010, "msg": "Account has insufficient balance for requested action."}
            self.balances[coin] = self.bal(coin) - qty
            self.locked[coin] = self.locked.get(coin, Decimal(0)) + qty
            o = {"symbol": sym, "orderId": oid, "type": typ, "side": "SELL", "origQty": str(qty),
                 "executedQty": "0", "stopPrice": p["stopPrice"], "price": p.get("price", "0"), "status": "NEW"}
            self.open[oid] = o
            return 200, {"symbol": sym, "orderId": oid, "status": "NEW"}
        return 400, {"code": -2010, "msg": "Unsupported in fake"}
