from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class LocationBase(BaseModel):
    name: str
    latitude: float
    longitude: float
    radius_meters: float = 100.0
    location_type: str

class LocationCreate(LocationBase):
    pass

class LocationUpdate(BaseModel):
    name: Optional[str] = None
    radius_meters: Optional[float] = None
    location_type: Optional[str] = None

class Location(LocationBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True
