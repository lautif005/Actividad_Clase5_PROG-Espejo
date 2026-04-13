from fastapi import APIRouter, Depends
from schemas.product_schema import ProductCreate, ProductOut
from services.product_service import ProductService

router = APIRouter(prefix="/products", tags=["products"])

def get_product_service():
    return ProductService()

@router.post("", response_model=ProductOut)
def create_product(data: ProductCreate, service: ProductService = Depends(get_product_service)):
    return service.create_product(data)
