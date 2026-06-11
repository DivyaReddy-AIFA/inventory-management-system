from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from app.db_handler.database import Base


class Notification(Base):

    __tablename__ = "notifications"

    id = Column(
        Integer,
        primary_key=True
    )

    message = Column(
        String(255)
    )

    type = Column(
        String(50)
    )