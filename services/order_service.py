from fastapi import HTTPException
from schemas.order_schema import OrderCreate
from models.order import Order
from models.order_item import OrderItem
from unit_of_work.uow import UnitOfWork

class OrderService:
    def __init__(self):
        self.uow = UnitOfWork()
        
    def create_order(self, data: OrderCreate):
        with self.uow as uow:
            order_entry = Order(user_email=data.user_email, total_amount=0.0)
            uow.orders.create(order_entry)
            uow.session.flush()
            
            total = 0.0
            items_response = []
            
            for item in data.items:
                product = uow.products.get_by_id(item.product_id)
                if not product:
                    raise HTTPException(status_code=404, detail="Producto no encontrado")
                
                unit_price = product.price
                quantity = item.quantity
                
                total += unit_price * quantity
                
                order_item = OrderItem(
                    order_id=order_entry.id,
                    product_id=product.id,
                    quantity=quantity,
                    unit_price=unit_price
                )
                uow.session.add(order_item)
                
                items_response.append({
                    "product_id": product.id,
                    "quantity": quantity,
                    "unit_price": unit_price
                })
                
            order_entry.total_amount = total
            
            response_data = {
                "id": order_entry.id,
                "user_email": order_entry.user_email,
                "total_amount": order_entry.total_amount,
                "items": items_response
            }
            return response_data

    def get_order(self, order_id: int):
        with self.uow as uow:
            order = uow.orders.get_by_id(order_id)
            if not order:
                raise HTTPException(status_code=404, detail="Orden no encontrada")
            
            items_data = []
            for item in order.items:
                items_data.append({
                    "product": {
                        "id": item.product.id,
                        "name": item.product.name,
                        "price": item.product.price
                    },
                    "quantity": item.quantity,
                    "unit_price": item.unit_price
                })
            
            return {
                "id": order.id,
                "user_email": order.user_email,
                "total_amount": order.total_amount,
                "items": items_data
            }

    def get_all_orders(self, offset: int, limit: int):
        with self.uow as uow:
            total, orders = uow.orders.get_all(offset=offset, limit=limit)
            
            data_response = []
            for o in orders:
                items_simple = []
                for i in o.items:
                    items_simple.append({
                        "product_id": i.product_id,
                        "quantity": i.quantity,
                        "unit_price": i.unit_price
                    })
                data_response.append({
                    "id": o.id,
                    "user_email": o.user_email,
                    "total_amount": o.total_amount,
                    "items": items_simple
                })
            
            return {"total": total, "data": data_response}
