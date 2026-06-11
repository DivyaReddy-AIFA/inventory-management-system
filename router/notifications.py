from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db_handler.dependencies import get_db

from app.models.notification import Notification

router = APIRouter(
    prefix="/notifications",
    tags=["Notifications"]
)


@router.get("/")
def get_notifications(
    db: Session = Depends(get_db)
):

    return db.query(
        Notification
    ).all()