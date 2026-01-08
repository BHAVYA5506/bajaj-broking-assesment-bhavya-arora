from flask import Blueprint, jsonify
from services.trade_service import get_trades

trades_api = Blueprint("trades", __name__)

@trades_api.get("/trades")
def trades():
    return jsonify([t.__dict__ for t in get_trades()])
