from sqlmodel import SQLModel, Field
from typing import Optional, List
from pydantic import BaseModel

class CartItem(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int
    product_id: int
    quantity: int
    price: float

class CartItemOut(BaseModel):
    product_id: int
    quantity: int

class CartOut(BaseModel):
    total: float
    items: List[CartItemOut]