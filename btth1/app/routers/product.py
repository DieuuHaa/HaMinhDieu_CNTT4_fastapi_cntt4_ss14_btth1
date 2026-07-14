from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.product import ProductCreate, ProductUpdate

from services import (
    get_all_products,
    get_product_by_id,
    create_product,
    update_product,
    delete_product
)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.get("/")
def read_products(db: Session = Depends(get_db)):
    return get_all_products(db)


@router.get("/{product_id}")
def read_product(product_id: int, db: Session = Depends(get_db)):
    return get_product_by_id(db, product_id)


@router.post("/")
def add_product(product: ProductCreate, db: Session = Depends(get_db)):
    return create_product(db, product)


@router.put("/{product_id}")
def edit_product(product_id: int,
                 product: ProductUpdate,
                 db: Session = Depends(get_db)):
    return update_product(db, product_id, product)


@router.delete("/{product_id}")
def remove_product(product_id: int,
                   db: Session = Depends(get_db)):
    return delete_product(db, product_id)