from sqlmodel import SQLModel, Field
from typing import Optional


class OrderItem(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)

    order_id: int = Field(index=True)
    product_id: int
    product_name: str

    price: float
    quantity: int
    subtotal: float
    