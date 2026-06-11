from app.service.audit import create_log

from app.repository.category_repository import (
    create_category,
    get_category_by_name,
    get_all_categories,
    get_category_by_id,
    update_category,
    delete_category
)


def create_category_service(
    db,
    category
):

    existing = get_category_by_name(
        db,
        category.name
    )

    if existing:
        return None

    created_category = create_category(
        db,
        category
    )

    create_log(
        db,
        "CREATE_CATEGORY",
        created_category.name
    )

    return created_category


def get_all_categories_service(db):

    return get_all_categories(db)


def get_category_service(
    db,
    category_id
):

    return get_category_by_id(
        db,
        category_id
    )


def update_category_service(
    db,
    category_id,
    category
):

    updated_category = update_category(
        db,
        category_id,
        category
    )

    if updated_category:

        create_log(
            db,
            "UPDATE_CATEGORY",
            updated_category.name
        )

    return updated_category


def delete_category_service(
    db,
    category_id
):

    category = get_category_by_id(
        db,
        category_id
    )

    if not category:
        return None

    category_name = category.name

    deleted = delete_category(
        db,
        category_id
    )

    create_log(
        db,
        "DELETE_CATEGORY",
        category_name
    )

    return deleted