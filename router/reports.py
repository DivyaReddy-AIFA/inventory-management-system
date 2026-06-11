from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db_handler.dependencies import get_db
from app.models.products import Product

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/total-products")
def total_products(
    db: Session = Depends(get_db)
):

    return {
        "total_products":
        db.query(Product).count()
    }


@router.get("/available-stock")
def available_stock(
    db: Session = Depends(get_db)
):

    products = db.query(Product).filter(
        Product.stock_quantity > 0
    ).all()

    return products


@router.get("/out-of-stock")
def out_of_stock(
    db: Session = Depends(get_db)
):

    products = db.query(Product).filter(
        Product.stock_quantity == 0
    ).all()

    return products