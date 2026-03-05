from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db
import schemas, models
from utils.deps import get_current_user

router = APIRouter(
    prefix="/locations",
    tags=["Locations"],
    dependencies=[Depends(get_current_user)]
)

@router.get("/", response_model=List[schemas.Location])
def get_locations(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return db.query(models.Location).filter(models.Location.user_id == current_user.id).all()

@router.post("/", response_model=schemas.Location, status_code=status.HTTP_201_CREATED)
def create_location(location_in: schemas.LocationCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    new_location = models.Location(
        **location_in.model_dump(),
        user_id=current_user.id
    )
    db.add(new_location)
    db.commit()
    db.refresh(new_location)
    return new_location

@router.put("/{location_id}", response_model=schemas.Location)
def update_location(location_id: int, location_in: schemas.LocationUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    db_loc = db.query(models.Location).filter(models.Location.id == location_id, models.Location.user_id == current_user.id).first()
    if not db_loc:
        raise HTTPException(status_code=404, detail="Location not found")
    
    update_data = location_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_loc, key, value)
        
    db.commit()
    db.refresh(db_loc)
    return db_loc

@router.delete("/{location_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_location(location_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    db_loc = db.query(models.Location).filter(models.Location.id == location_id, models.Location.user_id == current_user.id).first()
    if not db_loc:
        raise HTTPException(status_code=404, detail="Location not found")
    
    db.delete(db_loc)
    db.commit()
    return None
