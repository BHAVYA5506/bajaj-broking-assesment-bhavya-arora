from flask import Flask
from api.instruments import instruments_api
from api.orders import orders_api
from api.trades import trades_api
from api.portfolio import portfolio_api

app = Flask(__name__)

app.register_blueprint(instruments_api, url_prefix="/api/v1")
app.register_blueprint(orders_api, url_prefix="/api/v1")
app.register_blueprint(trades_api, url_prefix="/api/v1")
app.register_blueprint(portfolio_api, url_prefix="/api/v1")

if __name__ == "__main__":
    app.run(debug=True)
