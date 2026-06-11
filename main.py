from fastapi import FastAPI

from app.db_handler.database import Base
from app.db_handler.database import engine


from app.models.categories import Category
from app.models.products import Product
from app.models.users import User
from app.models.stock_transactions import StockTransaction
from app.models.audit_logs import AuditLog
from app.models.notification import Notification

from router.products import router as product_router
from router.categories import router as category_router
from router.stock import router as stock_router
from router.auth import router as auth_router
from router.reports import router as reports_router
from router.notifications import router as notifications_router

from core.logger import log_requests
from core.exceptions import global_exception_handler
from router.audit_logs import router as audit_logs_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Inventory Management System"
)

app.middleware("http")(log_requests)


app.add_exception_handler(
    Exception,
    global_exception_handler
)


app.include_router(product_router)
app.include_router(category_router)
app.include_router(stock_router)
app.include_router(auth_router)
app.include_router(reports_router)
app.include_router(notifications_router)
app.include_router(audit_logs_router)


@app.get("/")
def home():
    return {
        "message": "Inventory API Running"
    }
