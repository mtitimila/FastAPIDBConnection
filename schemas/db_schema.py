from pydantic import BaseModel, Field



class ItemSchema(BaseModel):
    item_name: str = Field(..., min_length=10, max_length=255)
    item_description: str = Field(..., min_length=10, max_length=1500)
    item_price: float = Field(..., ge=0.01)
