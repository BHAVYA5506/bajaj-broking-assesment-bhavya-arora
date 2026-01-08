from flask import Blueprint, jsonify
from services.portfolio_service import get_portfolio

portfolio_api = Blueprint("portfolio", __name__)

@portfolio_api.get("/portfolio")
def portfolio():
    return jsonify(get_portfolio())
