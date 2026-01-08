from storage.inmemory_db import InMemoryDB

def get_portfolio():
    result = []
    for symbol, data in InMemoryDB.portfolio.items():
        price = InMemoryDB.instruments[symbol].lastTradedPrice
        result.append({
            "symbol": symbol,
            "quantity": data["quantity"],
            "averagePrice": data["avg"],
            "currentValue": data["quantity"] * price
        })
    return result
