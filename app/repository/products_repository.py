from sqlalchemy.orm import Session

from app.models.products import Product


def create_product(
    db: Session,
    product
):

    new_product = Product(
        name=product.name,
        description=product.description,
        price=product.price,
        stock_quantity=product.stock_quantity,
        category_id=product.category_id
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


def get_all_products(db):

    return db.query(Product).all()


def get_product_by_id(
    db,
    product_id
):

    return (
        db.query(Product)
        .filter(Product.id == product_id)
        .first()
    )


def update_product(
    db,
    product_id,
    product
):

    db_product = get_product_by_id(
        db,
        product_id
    )

    if not db_product:
        return None

    db_product.name = product.name
    db_product.description = product.description
    db_product.price = product.price
    db_product.stock_quantity = product.stock_quantity
    db_product.category_id = product.category_id

    db.commit()
    db.refresh(db_product)

    return db_product


def delete_product(
    db,
    product_id
):

    db_product = get_product_by_id(
        db,
        product_id
    )

    if not db_product:
        return False

    db.delete(db_product)
    db.commit()

    return True


def search_products(
    db,
    product_name
):

    return (
        db.query(Product)
        .filter(
            Product.name.ilike(
                f"%{product_name}%"
            )
        )
        .all()
    )