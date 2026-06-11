from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db_handler.dependencies import get_db

from app.schemas.categories import CategoryCreate

from app.service.category_service import (
    create_category_service,
    get_all_categories_service,
    get_category_service,
    update_category_service,
    delete_category_service
)

router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.post("/")
def create_category(
    category: CategoryCreate,
    db: Session = Depends(get_db)
):

    result = create_category_service(
        db,
        category
    )

    if result is None:
        raise HTTPException(
            status_code=400,
            detail="Category already exists"
        )

    return result


@router.get("/")
def get_categories(
    db: Session = Depends(get_db)
):

    return get_all_categories_service(db)


@router.get("/{category_id}")
def get_category(
    category_id: int,
    db: Session = Depends(get_db)
):

    category = get_category_service(
        db,
        category_id
    )

    if not category:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    return category


@router.put("/{category_id}")
def update_category_endpoint(
    category_id: int,
    category: CategoryCreate,
    db: Session = Depends(get_db)
):

    updated = update_category_service(
        db,
        category_id,
        category
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    return updated


@router.delete("/{category_id}")
def delete_category_endpoint(
    category_id: int,
    db: Session = Depends(get_db)
):

    deleted = delete_category_service(
        db,
        category_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    return {
        "message": "Category deleted successfully"
    }