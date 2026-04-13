from fastapi import APIRouter, Depends, Query
from schemas.order_schema import OrderCreate, OrderOut, OrderDetailOut, PaginatedOrdersOut
from services.order_service import OrderService

router = APIRouter(prefix="/orders", tags=["orders"])

def get_order_service():
    return OrderService()

@router.post("", response_model=OrderOut)
def create_order(data: OrderCreate, service: OrderService = Depends(get_order_service)):
    return service.create_order(data)

@router.get("/{id}", response_model=OrderDetailOut)
def get_order(id: int, service: OrderService = Depends(get_order_service)):
    return service.get_order(id)

@router.get("", response_model=PaginatedOrdersOut)
def get_orders(
    offset: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    service: OrderService = Depends(get_order_service)
):
    return service.get_all_orders(offset=offset, limit=limit)
