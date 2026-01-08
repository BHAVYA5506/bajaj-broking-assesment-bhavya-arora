from dataclasses import dataclass

@dataclass
class Trade:
    tradeId: str
    orderId: str
    symbol: str
    quantity: int
    executionPrice: float
    timestamp: float
