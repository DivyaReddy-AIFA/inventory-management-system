
from app.models.audit_logs import AuditLog


def create_log(
    db,
    action,
    entity
):

    log = AuditLog(
        action=action,
        entity=entity
    )

    db.add(log)
    db.commit()

    return log