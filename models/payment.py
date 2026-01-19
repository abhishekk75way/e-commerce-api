from sqlmodel import SQLModel, Field
from sqlalchemy import Column, Enum as SAEnum
from enum import Enum
from typing import Optional
from datetime import datetime


class PaymentStatus(str, Enum):
    initiated = "initiated"
    success = "success"
    failed = "failed"
    refunded = "refunded"

class Payment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    order_id: int = Field(index=True)
    payment_id: str

    status: PaymentStatus = Field(
        sa_column=Column(
            SAEnum(PaymentStatus, name="paymentstatus"),
            nullable=False,
            index=True  
        )
    )

    amount: float
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
