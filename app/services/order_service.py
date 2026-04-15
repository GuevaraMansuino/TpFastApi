from sqlmodel import Session, select
from fastapi import HTTPException

from app.models.product import Product
from app.models.order import Order
from app.models.order_item import OrderItem

def create_order(session: Session, order_data):
    order = Order(user_email=order_data.user_email)
    session.add(order)
    session.flush()  # obtenemos ID sin commit

    total = 0
    items_response = []

    for item in order_data.items:
        product = session.exec(
            select(Product).where(Product.id == item.product_id)
        ).first()

        if not product:
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        unit_price = product.price
        subtotal = unit_price * item.quantity
        total += subtotal

        order_item = OrderItem(
            order_id=order.id,
            product_id=product.id,
            quantity=item.quantity,
            unit_price=unit_price
        )

        session.add(order_item)

        items_response.append({
            "product_id": product.id,
            "quantity": item.quantity,
            "unit_price": unit_price
        })

    order.total_amount = total

    session.commit()
    session.refresh(order)

    return {
        "id": order.id,
        "user_email": order.user_email,
        "total_amount": total,
        "items": items_response
    }