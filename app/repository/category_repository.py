from sqlalchemy.orm import Session

from app.models.categories import Category


def create_category(db: Session, category):

    new_category = Category(
        name=category.name,
        description=category.description
    )

    db.add(new_category)
    db.commit()
    db.refresh(new_category)

    return new_category


def get_category_by_name(
    db: Session,
    category_name: str
):

    return (
        db.query(Category)
        .filter(Category.name == category_name)
        .first()
    )


def get_all_categories(db: Session):

    return db.query(Category).all()


def get_category_by_id(
    db: Session,
    category_id: int
):

    return (
        db.query(Category)
        .filter(Category.id == category_id)
        .first()
    )


def update_category(
    db: Session,
    category_id: int,
    category
):

    db_category = get_category_by_id(
        db,
        category_id
    )

    if not db_category:
        return None

    db_category.name = category.name
    db_category.description = category.description

    db.commit()
    db.refresh(db_category)

    return db_category


def delete_category(
    db: Session,
    category_id: int
):

    db_category = get_category_by_id(
        db,
        category_id
    )

    if not db_category:
        return False

    db.delete(db_category)
    db.commit()

    return True