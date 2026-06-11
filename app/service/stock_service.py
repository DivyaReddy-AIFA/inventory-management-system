from app.repository.stock import (
    get_product_by_id,
    get_low_stock_products
)

from app.models.stock_transactions import StockTransaction

from app.service.audit import create_log


def add_stock_service(
    db,
    product_id,
    quantity
):

    product = get_product_by_id(
        db,
        product_id
    )

    if not product:
        return None

    product.stock_quantity += quantity

    transaction = StockTransaction(
        product_id=product.id,
        quantity=quantity,
        transaction_type="ADD"
    )

    db.add(transaction)

    db.commit()
    db.refresh(product)

    create_log(
        db,
        "ADD_STOCK",
        product.name
    )

    return product


def remove_stock_service(
    db,
    product_id,
    quantity
):

    product = get_product_by_id(
        db,
        product_id
    )

    if not product:
        return None

    if product.stock_quantity < quantity:
        return False

    product.stock_quantity -= quantity

    transaction = StockTransaction(
        product_id=product.id,
        quantity=quantity,
        transaction_type="REMOVE"
    )

    db.add(transaction)

    db.commit()
    db.refresh(product)

    create_log(
        db,
        "REMOVE_STOCK",
        product.name
    )

    return product


def update_stock_service(
    db,
    product_id,
    quantity
):

    product = get_product_by_id(
        db,
        product_id
    )

    if not product:
        return None

    old_quantity = product.stock_quantity

    product.stock_quantity = quantity

    transaction = StockTransaction(
        product_id=product.id,
        quantity=quantity - old_quantity,
        transaction_type="UPDATE"
    )

    db.add(transaction)

    db.commit()
    db.refresh(product)

    create_log(
        db,
        "UPDATE_STOCK",
        product.name
    )

    return product


def low_stock_service(
    db
):

    return get_low_stock_products(
        db
    )
