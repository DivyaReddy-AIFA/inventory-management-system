
from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime

from datetime import datetime

from app.db_handler.database import Base


class AuditLog(Base):

    __tablename__ = "audit_logs"

    id = Column(
        Integer,
        primary_key=True
    )

    action = Column(
        String(100)
    )

    entity = Column(
        String(100)
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )