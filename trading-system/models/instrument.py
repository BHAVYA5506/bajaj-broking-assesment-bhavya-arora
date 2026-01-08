from dataclasses import dataclass

@dataclass
class Instrument:
    symbol: str
    exchange: str
    instrumentType: str
    lastTradedPrice: float
