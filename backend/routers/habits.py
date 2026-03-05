from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from database import get_db
import schemas, models
from utils.deps import get_current_user
from services.habit_service import analyze_user_habits

router = APIRouter(
    prefix="/habits",
    tags=["Habits"],
    dependencies=[Depends(get_current_user)]
)

@router.get("/", response_model=List[schemas.Habit])
def get_habits(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return db.query(models.Habit).filter(models.Habit.user_id == current_user.id).all()

@router.post("/detect", response_model=List[schemas.Habit])
def trigger_habit_detection(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    """Run AI habit detection based on activity logs."""
    # analyze_user_habits(db, current_user.id)
    return db.query(models.Habit).filter(models.Habit.user_id == current_user.id).all()
