from database import SessionLocal
from repositories.product_repo import ProductRepository
from repositories.order_repo import OrderRepository

class UnitOfWork:
    def __init__(self):
        self.session_factory = SessionLocal
        
    def __enter__(self):
        self.session = self.session_factory()
        self.products = ProductRepository(self.session)
        self.orders = OrderRepository(self.session)
        return self
        
    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            self.session.rollback()
        else:
            self.session.commit()
        self.session.close()
