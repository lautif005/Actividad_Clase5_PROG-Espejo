from sqlmodel import Session, select, func
from models.order import Order
from typing import List, Tuple

class OrderRepository:
    def __init__(self, session: Session):
        self.session = session
        
    def create(self, order: Order) -> Order:
        self.session.add(order)
        return order
        
    def get_by_id(self, id: int) -> Order | None:
        return self.session.get(Order, id)
        
    def get_all(self, offset: int = 0, limit: int = 10) -> Tuple[int, List[Order]]:
        statement = select(func.count(Order.id))
        total = self.session.execute(statement).scalar_one()
        
        statement_orders = select(Order).offset(offset).limit(limit)
        orders = self.session.execute(statement_orders).scalars().all()
        return total, list(orders)
