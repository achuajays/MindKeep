from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class DailyReviewBase(BaseModel):
    places_visited: int = 0
    tasks_completed: int = 0
    tasks_missed: int = 0
    ai_summary: Optional[str] = None
    ai_tip: Optional[str] = None

class DailyReviewCreate(DailyReviewBase):
    date: Optional[datetime] = None

class DailyReview(DailyReviewBase):
    id: int
    user_id: int
    date: datetime
    created_at: datetime

    class Config:
        from_attributes = True
