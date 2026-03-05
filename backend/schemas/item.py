from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ItemBase(BaseModel):
    name: str
    category: str
    is_active: bool = True

class ItemCreate(ItemBase):
    pass

class ItemUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    is_active: Optional[bool] = None

class Item(ItemBase):
    id: int
    user_id: int
    frequency_score: float
    created_at: datetime

    class Config:
        from_attributes = True
