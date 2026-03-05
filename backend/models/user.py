import datetime
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship

from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    full_name = Column(String)
    hashed_password = Column(String)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    items = relationship("Item", back_populates="owner")
    locations = relationship("Location", back_populates="owner")
    reminders = relationship("Reminder", back_populates="owner")
    habits = relationship("Habit", back_populates="owner")
    daily_reviews = relationship("DailyReview", back_populates="owner")
