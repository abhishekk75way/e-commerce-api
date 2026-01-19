from pydantic import BaseModel, Field

class CartAdd(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)

class CartUpdate(BaseModel):
    quantity: int = Field(gt=0)
