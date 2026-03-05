import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship

from database import Base

class Habit(Base):
    __tablename__ = "habits"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    description = Column(String)
    pattern_type = Column(String) # daily, weekly, location
    frequency = Column(Float, default=1.0) # Used to rate habit strength
    items = Column(JSON, default=list) # List of related items strings/IDs
    
    last_detected_at = Column(DateTime, default=datetime.datetime.utcnow)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    owner = relationship("User", back_populates="habits")
