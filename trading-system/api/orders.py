from flask import Blueprint, request, jsonify
from services.order_service import place_order
from models.enums import OrderType, OrderStyle
from storage.inmemory_db import InMemoryDB

orders_api = Blueprint("orders", __name__)

@orders_api.post("/orders")
def create_order():
    data = request.json
    order = place_order(
        data["symbol"],
        OrderType(data["orderType"]),
        OrderStyle(data["orderStyle"]),
        data["quantity"],
        data.get("price")
    )
    return jsonify(order.__dict__)

@orders_api.get("/orders/<order_id>")
def get_order(order_id):
    return jsonify(InMemoryDB.orders[order_id].__dict__)
