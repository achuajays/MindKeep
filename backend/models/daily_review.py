import datetime
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from database import Base

class DailyReview(Base):
    __tablename__ = "daily_reviews"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    date = Column(DateTime, default=datetime.datetime.utcnow)
    places_visited = Column(Integer, default=0)
    tasks_completed = Column(Integer, default=0)
    tasks_missed = Column(Integer, default=0)
    
    ai_summary = Column(String, nullable=True)
    ai_tip = Column(String, nullable=True)
    
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    owner = relationship("User", back_populates="daily_reviews")
