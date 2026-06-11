from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.db_handler.dependencies import get_db

from app.schemas.products import ProductCreate
from core.rbac import require_role

from app.service.products_service import (
    create_product_service,
    get_all_products_service,
    get_product_service,
    update_product_service,
    delete_product_service,
    search_products_service
)

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)


@router.post(
    "/",
    dependencies=[
        Depends(
            require_role(
                ["admin", "manager"]
            )
        )
    ]
)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):

    return create_product_service(
        db,
        product
    )


@router.get("/")
def get_products(
    db: Session = Depends(get_db)
):

    return get_all_products_service(db)


@router.get("/{product_id}")
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    product = get_product_service(
        db,
        product_id
    )

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


@router.put(
    "/{product_id}",
    dependencies=[
        Depends(
            require_role(
                ["admin", "manager"]
            )
        )
    ]
)
def update_product_endpoint(
    product_id: int,
    product: ProductCreate,
    db: Session = Depends(get_db)
):

    updated = update_product_service(
        db,
        product_id,
        product
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return updated


@router.delete(
    "/{product_id}",
    dependencies=[
        Depends(
            require_role(
                ["admin"]
            )
        )
    ]
)
def delete_product_endpoint(
    product_id: int,
    db: Session = Depends(get_db)
):

    deleted = delete_product_service(
        db,
        product_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "message": "Product deleted successfully"
    }


@router.get("/search/{name}")
def search_product(
    name: str,
    db: Session = Depends(get_db)
):

    return search_products_service(
        db,
        name
    )