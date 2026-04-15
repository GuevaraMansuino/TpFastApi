from pydantic import BaseModel, Field, EmailStr
from typing import List

class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)

class OrderCreate(BaseModel):
    user_email: EmailStr
    items: List[OrderItemCreate]

class OrderItemResponse(BaseModel):
    product_id: int
    quantity: int
    unit_price: float

class OrderResponse(BaseModel):
    id: int
    user_email: str
    total_amount: float
    items: List[OrderItemResponse]

class OrderDetailItem(BaseModel):
    product: dict
    quantity: int
    unit_price: float

class OrderDetail(BaseModel):
    id: int
    user_email: str
    total_amount: float
    items: List[OrderDetailItem]