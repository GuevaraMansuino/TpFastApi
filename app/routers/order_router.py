from fastapi import APIRouter, Depends
from sqlmodel import Session, select
from sqlalchemy import func

from app.db import get_session
from app.services.order_service import create_order
from app.schemas.order import OrderCreate
from app.models.order import Order

router = APIRouter()

@router.post("/orders")
def create(order: OrderCreate, session: Session = Depends(get_session)):
    return create_order(session, order)


@router.get("/orders/{order_id}")
def get_order(order_id: int, session: Session = Depends(get_session)):
    order = session.get(Order, order_id)

    if not order:
        return {"detail": "Orden no encontrada"}

    return {
        "id": order.id,
        "user_email": order.user_email,
        "total_amount": order.total_amount,
        "items": [
            {
                "product": {
                    "id": item.product.id,
                    "name": item.product.name,
                    "price": item.product.price
                },
                "quantity": item.quantity,
                "unit_price": item.unit_price
            }
            for item in order.items
        ]
    }



@router.get("/orders")
def list_orders(offset: int = 0, limit: int = 10, session: Session = Depends(get_session)):
    
    total = session.exec(
        select(func.count()).select_from(Order)
    ).one()

    orders = session.exec(
        select(Order).offset(offset).limit(limit)
    ).all()

    return {
        "total": total,
        "data": orders
    }