import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from database import Base

class Reminder(Base):
    __tablename__ = "reminders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    location_id = Column(Integer, ForeignKey("locations.id"), nullable=True)
    
    title = Column(String)
    body = Column(String)
    reminder_type = Column(String) # location, routine, weather, smart
    status = Column(String, default="pending") # pending, dismissed, completed
    confidence_score = Column(Float, default=1.0) # Used by AI predictions
    
    triggered_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    owner = relationship("User", back_populates="reminders")
    location = relationship("Location", back_populates="reminders")
