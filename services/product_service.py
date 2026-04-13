from schemas.product_schema import ProductCreate
from unit_of_work.uow import UnitOfWork

class ProductService:
    def __init__(self):
        self.uow = UnitOfWork()
        
    def create_product(self, data: ProductCreate):
        with self.uow as uow:
            product = uow.products.create(data.model_dump())
            # Forzamos vaciar/refrescar si hace falta, o simplemente lo transformamos 
            # a un dict antes de cerrar para evitar DetachedInstanceError.
            # En SQLAlchemy 2 + SQLModel devolver el modelo despues del cierre puede causar error.
            uow.session.flush()
            return {
                "id": product.id,
                "name": product.name,
                "price": product.price
            }
