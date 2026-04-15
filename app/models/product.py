from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional

class Product(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    price: float

    order_items: List["OrderItem"] = Relationship(back_populates="product")