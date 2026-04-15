from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.db import get_session
from app.models.product import Product
from app.schemas.product import ProductCreate

router = APIRouter()

@router.post("/products")
def create_product(product: ProductCreate, session: Session = Depends(get_session)):
    db_product = Product.from_orm(product)
    session.add(db_product)
    session.commit()
    session.refresh(db_product)
    return db_product