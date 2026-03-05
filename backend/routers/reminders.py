from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from database import get_db
import schemas, models
from utils.deps import get_current_user
from services.reminder_service import generate_smart_reminders

router = APIRouter(
    prefix="/reminders",
    tags=["Reminders"],
    dependencies=[Depends(get_current_user)]
)

@router.get("/", response_model=List[schemas.Reminder])
def get_reminders(status_filter: str = None, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    query = db.query(models.Reminder).filter(models.Reminder.user_id == current_user.id)
    if status_filter:
        query = query.filter(models.Reminder.status == status_filter)
    return query.all()

@router.post("/", response_model=schemas.Reminder, status_code=status.HTTP_201_CREATED)
def create_reminder(reminder_in: schemas.ReminderCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    new_reminder = models.Reminder(
        **reminder_in.model_dump(),
        user_id=current_user.id
    )
    db.add(new_reminder)
    db.commit()
    db.refresh(new_reminder)
    return new_reminder

@router.patch("/{reminder_id}", response_model=schemas.Reminder)
def update_reminder_status(reminder_id: int, reminder_upd: schemas.ReminderUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    db_rem = db.query(models.Reminder).filter(models.Reminder.id == reminder_id, models.Reminder.user_id == current_user.id).first()
    if not db_rem:
        raise HTTPException(status_code=404, detail="Reminder not found")
    
    update_data = reminder_upd.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_rem, key, value)
        
    db.commit()
    db.refresh(db_rem)
    return db_rem

@router.post("/trigger")
def trigger_location_check(location_id: int, action: str, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    """Trigger a 'leaving' or 'arriving' location check to generate dynamic smart reminders."""
    # In a real app, this would query habits and invoke reminder_service
    context = {"location_id": location_id, "action": action}
    # generate_smart_reminders(db, current_user.id, context)
    return {"message": f"Trigger check queued for {action} at location {location_id}"}
