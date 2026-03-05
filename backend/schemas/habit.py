from pydantic import BaseModel
from typing import List, Any
from datetime import datetime

class HabitBase(BaseModel):
    description: str
    pattern_type: str
    frequency: float = 1.0
    items: List[Any] = []

class HabitCreate(HabitBase):
    pass

class Habit(HabitBase):
    id: int
    user_id: int
    last_detected_at: datetime
    created_at: datetime

    class Config:
        from_attributes = True
