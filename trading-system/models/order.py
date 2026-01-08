from dataclasses import dataclass
from typing import Optional
from models.enums import OrderType, OrderStyle, OrderStatus

@dataclass
class Order:
    orderId: str
    symbol: str
    orderType: OrderType
    orderStyle: OrderStyle
    quantity: int
    price: Optional[float]
    status: OrderStatus
    timestamp: float
