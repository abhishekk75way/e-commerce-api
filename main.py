from fastapi import FastAPI
from db.db import create_db_and_tables
from routes import auth_router, products_router, cart_router, orders_router, checkout_router, payment_router, admin_router

app = FastAPI(title="E-Commerce API", version="1.0.1", description="E-Commerce API Documentation", docs_url="/docs", redoc_url="/redoc", openapi_url="/openapi.json")

@app.on_event("startup")
def startup():
    create_db_and_tables()

app.include_router(auth_router)
app.include_router(products_router)
app.include_router(cart_router)
app.include_router(orders_router)
app.include_router(checkout_router)
app.include_router(payment_router)
app.include_router(admin_router)  