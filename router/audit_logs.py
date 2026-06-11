from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.db_handler.dependencies import get_db
from app.models.audit_logs import AuditLog

router = APIRouter(
    prefix="/audit-logs",
    tags=["Audit Logs"]
)


@router.get("/")
def get_logs(
    db: Session = Depends(get_db)
):

    return db.query(
        AuditLog
    ).all()