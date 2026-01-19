from fastapi import APIRouter, Depends
from sqlmodel import Session
from db.db import get_session
from services.payment_service import PaymentService

router = APIRouter(prefix="/payments", tags=["Payments"])


@router.post("/pay/{payment_id}")
def pay(payment_id: str, session: Session = Depends(get_session)):
    return PaymentService().pay(session, payment_id)

# @router.post("/success/{payment_id}")
# def success(payment_id: str, session: Session = Depends(get_session)):
#     return PaymentService().success(session, payment_id)

@router.post("/fail/{payment_id}")
def fail(payment_id: str, session: Session = Depends(get_session)):
    return PaymentService().fail(session, payment_id)
