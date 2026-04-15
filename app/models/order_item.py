from sqlmodel import SQLModel, Field, Relationship
from typing import Optional

class OrderItem(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    order_id: int = Field(foreign_key="order.id")
    product_id: int = Field(foreign_key="product.id")

    quantity: int
    unit_price: float

    order: "Order" = Relationship(back_populates="items")
    product: "Product" = Relationship(back_populates="order_items")