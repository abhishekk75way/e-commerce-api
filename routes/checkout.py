from core.dependencies import get_current_user_id
from services.cart_service import CartService
from fastapi import APIRouter, Depends, HTTPException
from services.checkout_service import CheckoutService
from db.db import get_session
from sqlmodel import Session

router = APIRouter(prefix="/checkout", tags=["Checkout"])


@router.post("/")
def checkout(
    session=Depends(get_session),
    user_id=Depends(get_current_user_id)
):
    return CheckoutService().checkout(session, user_id)
