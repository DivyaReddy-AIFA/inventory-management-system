from app.models.products import Product


def get_product_by_id(
    db,
    product_id
):
    return (
        db.query(Product)
        .filter(Product.id == product_id)
        .first()
    )


def get_low_stock_products(
    db,
    threshold=10
):
    return (
        db.query(Product)
        .filter(Product.stock_quantity < threshold)
        .all()
    )