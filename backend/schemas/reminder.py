from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class ReminderBase(BaseModel):
    title: str
    body: str
    reminder_type: str
    status: str = "pending"
    location_id: Optional[int] = None
    confidence_score: float = 1.0

class ReminderCreate(ReminderBase):
    pass

class ReminderUpdate(BaseModel):
    status: Optional[str] = None
    triggered_at: Optional[datetime] = None

class Reminder(ReminderBase):
    id: int
    user_id: int
    triggered_at: Optional[datetime] = None
    created_at: datetime

    class Config:
        from_attributes = True
