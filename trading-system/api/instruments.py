from flask import Blueprint, jsonify
from services.instrument_service import get_instruments

instruments_api = Blueprint("instruments", __name__)

@instruments_api.get("/instruments")
def instruments():
    return jsonify([i.__dict__ for i in get_instruments()])
