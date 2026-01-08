from models.instrument import Instrument

class InMemoryDB:
    instruments = {
        "AAPL": Instrument("AAPL", "NASDAQ", "EQUITY", 180.0),
        "TSLA": Instrument("TSLA", "NASDAQ", "EQUITY", 250.0),
    }
    orders = {}
    trades = []
    portfolio = {}
