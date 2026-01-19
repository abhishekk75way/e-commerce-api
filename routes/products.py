from fastapi import APIRouter, Depends, Query
from sqlmodel import Session
from schemas.product import ProductCreate, ProductResponse
from services.product_service import ProductService
from db.db import get_session
from typing import Optional
from core.dependencies import admin_required

router = APIRouter(prefix="/products", tags=["Products"])
service = ProductService()

@router.post("/", response_model=ProductResponse)
def create_product(
    product: ProductCreate,
    session: Session = Depends(get_session),
    _ = Depends(admin_required)
):
    return service.create(session, product)

@router.get("/")
def list_products(
    search: Optional[str] = Query(None, example="iphone"),
    category: Optional[str] = Query(None, example="electronics"),
    min_price: Optional[float] = Query(None, ge=0),
    max_price: Optional[float] = Query(None, ge=0),
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    session: Session = Depends(get_session)
):
    return service.list_products(
        session,
        search,
        category,
        min_price,
        max_price,
        page,
        size
    )
