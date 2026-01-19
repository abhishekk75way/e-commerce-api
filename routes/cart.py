from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from schemas.cart import CartAdd, CartUpdate
from services.cart_service import CartService
from db.db import get_session
from core.dependencies import get_current_user_id

router = APIRouter(prefix="/cart", tags=["Cart"])
service = CartService()

@router.post("/add")
def add_to_cart(
    data: CartAdd,
    session: Session = Depends(get_session),
    user_id: int = Depends(get_current_user_id),
):
    try:
        return service.add_to_cart(
            session,
            user_id,
            data.product_id,
            data.quantity,
        )
    except ValueError as e:
        raise HTTPException(400, str(e))


@router.put("/update/{product_id}")
def update_cart(
    product_id: int,
    data: CartUpdate,
    session: Session = Depends(get_session),
    user_id: int = Depends(get_current_user_id),
):
    try:
        return service.update_quantity(
            session,
            user_id,
            product_id,
            data.quantity,
        )
    except ValueError as e:
        raise HTTPException(400, str(e))


@router.delete("/remove/{product_id}")
def remove_from_cart(
    product_id: int,
    session: Session = Depends(get_session),
    user_id: int = Depends(get_current_user_id),
):
    try:
        service.remove_item(session, user_id, product_id)
        return {"message": "Item removed"}
    except ValueError as e:
        raise HTTPException(404, str(e))


@router.get("/")
def view_cart(
    session: Session = Depends(get_session),
    user_id: int = Depends(get_current_user_id),
):
    return service.view_cart(session, user_id)
