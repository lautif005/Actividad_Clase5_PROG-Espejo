from typing import Optional, List, TYPE_CHECKING
from sqlmodel import SQLModel, Field, Relationship

if TYPE_CHECKING:
    from .order_item import OrderItem

class Product(SQLModel, table=True):
    __tablename__ = "producto"
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    price: float

    # Relacion
    order_items: List["OrderItem"] = Relationship(back_populates="product")
