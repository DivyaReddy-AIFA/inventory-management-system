from app.service.audit import create_log

from app.repository.products_repository import (
    create_product,
    get_all_products,
    get_product_by_id,
    update_product,
    delete_product,
    search_products
)


def create_product_service(
    db,
    product
):

    created_product = create_product(
        db,
        product
    )

    create_log(
        db,
        "CREATE_PRODUCT",
        created_product.name
    )

    return created_product


def get_all_products_service(db):

    return get_all_products(db)


def get_product_service(
    db,
    product_id
):

    return get_product_by_id(
        db,
        product_id
    )


def update_product_service(
    db,
    product_id,
    product
):

    updated_product = update_product(
        db,
        product_id,
        product
    )

    if updated_product:

        create_log(
            db,
            "UPDATE_PRODUCT",
            updated_product.name
        )

    return updated_product


def delete_product_service(
    db,
    product_id
):

    product = get_product_by_id(
        db,
        product_id
    )

    if not product:
        return None

    product_name = product.name

    deleted = delete_product(
        db,
        product_id
    )

    create_log(
        db,
        "DELETE_PRODUCT",
        product_name
    )

    return deleted


def search_products_service(
    db,
    product_name
):

    return search_products(
        db,
        product_name
    )








