from fastapi import APIRouter, Depends
from sqlmodel import Session

from db.db import get_session
from services.order_service import OrderService
from core.dependencies import get_current_user_id
from models.order import OrderStatus

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.get("/")
def my_orders(
    session: Session = Depends(get_session),
    user_id: int = Depends(get_current_user_id)
):
    return OrderService().get_user_orders(session, user_id)


@router.get("/{order_id}")
def order_detail(
    order_id: int,
    session=Depends(get_session),
    user_id: int = Depends(get_current_user_id)
):
    return OrderService().get_order_detail(session, user_id, order_id)

@router.patch("/{order_id}/cancel")
def cancel_order(
    order_id: int,
    session: Session = Depends(get_session),
    user_id: int = Depends(get_current_user_id),
):
    return OrderService().update_order_status(
        session=session,
        user_id=user_id,
        order_id=order_id,
        new_status=OrderStatus.cancelled,
    )

@router.patch("/{order_id}/ship")
def ship_order(
    order_id: int,
    session: Session = Depends(get_session),
    user_id: int = Depends(get_current_user_id),
):
    return OrderService().update_status(
        session,
        order_id,
        user_id,
        OrderStatus.shipped,
    )

@router.patch("/{order_id}/deliver")
def deliver_order(
    order_id: int,
    session: Session = Depends(get_session),
    user_id: int = Depends(get_current_user_id),
):
    return OrderService().update_status(
        session,
        order_id,
        user_id,
        OrderStatus.delivered,
    )
