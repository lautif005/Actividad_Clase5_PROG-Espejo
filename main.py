from fastapi import FastAPI
from database import engine
from sqlmodel import SQLModel

from models import Product, Order, OrderItem

from routers.product_router import router as product_router
from routers.order_router import router as order_router

SQLModel.metadata.create_all(engine)

app = FastAPI(title="Sistema de Órdenes API")

app.include_router(product_router)
app.include_router(order_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
