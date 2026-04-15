from fastapi import FastAPI
from app.db import create_db
from app.routers import product_router, order_router

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db()

app.include_router(product_router.router)
app.include_router(order_router.router)