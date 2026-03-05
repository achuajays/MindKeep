import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from database import Base

class Location(Base):
    __tablename__ = "locations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    name = Column(String, index=True)
    latitude = Column(Float)
    longitude = Column(Float)
    radius_meters = Column(Float, default=100.0)
    location_type = Column(String) # e.g. home, office, store, gym
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    owner = relationship("User", back_populates="locations")
    reminders = relationship("Reminder", back_populates="location")
