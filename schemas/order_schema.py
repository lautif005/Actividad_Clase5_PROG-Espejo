from pydantic import BaseModel, Field
from typing import List
from schemas.product_schema import ProductOut

class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(gt=0, description="Input should be greater than 0")

class OrderCreate(BaseModel):
    user_email: str
    items: List[OrderItemCreate]

class OrderItemOut(BaseModel):
    product_id: int
    quantity: int
    unit_price: float

class OrderOut(BaseModel):
    id: int
    user_email: str
    total_amount: float
    items: List[OrderItemOut]

class OrderDetailItemOut(BaseModel):
    product: ProductOut
    quantity: int
    unit_price: float

class OrderDetailOut(BaseModel):
    id: int
    user_email: str
    total_amount: float
    items: List[OrderDetailItemOut]

class PaginatedOrdersOut(BaseModel):
    total: int
    data: List[OrderOut]
