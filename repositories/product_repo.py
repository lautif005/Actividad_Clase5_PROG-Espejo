from sqlmodel import Session
from models.product import Product

class ProductRepository:
    def __init__(self, session: Session):
        self.session = session
        
    def get_by_id(self, id: int) -> Product | None:
        return self.session.get(Product, id)
        
    def create(self, data: dict) -> Product:
        product = Product(**data)
        self.session.add(product)
        return product
