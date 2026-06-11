from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.db_handler.dependencies import get_db

from app.schemas.stock import StockUpdate

from app.service.stock_service import (
    add_stock_service,
    remove_stock_service,
    update_stock_service,
    low_stock_service
)

router = APIRouter(
    prefix="/stock",
    tags=["Stock"]
)


@router.post("/add/{product_id}")
def add_stock(
    product_id: int,
    stock: StockUpdate,
    db: Session = Depends(get_db)
):

    product = add_stock_service(
        db,
        product_id,
        stock.quantity
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


@router.post("/remove/{product_id}")
def remove_stock(
    product_id: int,
    stock: StockUpdate,
    db: Session = Depends(get_db)
):

    product = remove_stock_service(
        db,
        product_id,
        stock.quantity
    )

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if product is False:
        raise HTTPException(
            status_code=400,
            detail="Insufficient stock"
        )

    return product


@router.put("/update/{product_id}")
def update_stock(
    product_id: int,
    stock: StockUpdate,
    db: Session = Depends(get_db)
):

    product = update_stock_service(
        db,
        product_id,
        stock.quantity
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


@router.get("/low-stock")
def low_stock_products(
    db: Session = Depends(get_db)
):

    return low_stock_service(db)