import time, uuid
from models.order import Order
from models.trade import Trade
from models.enums import OrderStatus, OrderType, OrderStyle
from storage.inmemory_db import InMemoryDB
from utils.validators import validate_order

def place_order(symbol, orderType, orderStyle, quantity, price=None):
    validate_order(quantity, orderStyle, price)
    instrument = InMemoryDB.instruments[symbol]

    order = Order(
        orderId=str(uuid.uuid4()),
        symbol=symbol,
        orderType=orderType,
        orderStyle=orderStyle,
        quantity=quantity,
        price=price,
        status=OrderStatus.PLACED,
        timestamp=time.time()
    )

    execution_price = instrument.lastTradedPrice if orderStyle == OrderStyle.MARKET else price
    order.status = OrderStatus.EXECUTED
    InMemoryDB.orders[order.orderId] = order

    trade = Trade(
        tradeId=str(uuid.uuid4()),
        orderId=order.orderId,
        symbol=symbol,
        quantity=quantity,
        executionPrice=execution_price,
        timestamp=time.time()
    )
    InMemoryDB.trades.append(trade)

    signed_qty = quantity if orderType == OrderType.BUY else -quantity
    holding = InMemoryDB.portfolio.get(symbol, {"quantity": 0, "avg": 0})
    new_qty = holding["quantity"] + signed_qty
    InMemoryDB.portfolio[symbol] = {"quantity": new_qty, "avg": execution_price}
    return order
