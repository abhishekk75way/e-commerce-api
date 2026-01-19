from sqlmodel import SQLModel, Field
from typing import Optional
from enum import Enum
from datetime import datetime


class OrderStatus(str, Enum):
    pending = "pending"        
    paid = "paid"              
    shipped = "shipped"        
    delivered = "delivered"    
    cancelled = "cancelled"    

class Order(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    user_id: int = Field(index=True)
    total_amount: float

    status: OrderStatus = Field(
        default=OrderStatus.pending,
        index=True
    )

    razorpay_order_id: Optional[str] = None
    razorpay_payment_id: Optional[str] = None
    razorpay_signature: Optional[str] = None

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)