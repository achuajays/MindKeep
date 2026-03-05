from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from database import get_db
import schemas, models
from utils.deps import get_current_user
from services.ai_service import generate_daily_review

router = APIRouter(
    prefix="/daily-review",
    tags=["Daily Review"],
    dependencies=[Depends(get_current_user)]
)

@router.get("/", response_model=List[schemas.DailyReview])
def get_daily_reviews(limit: int = 7, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return db.query(models.DailyReview).filter(
        models.DailyReview.user_id == current_user.id
    ).order_by(models.DailyReview.date.desc()).limit(limit).all()

@router.post("/generate", response_model=schemas.DailyReview)
async def generate_review(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    """AI-generate a daily review summary and tip."""
    # Placeholder log creation
    activities = [] 
    
    # Call Groq AI to generate summary
    ai_response = await generate_daily_review(activities)
    
    new_review = models.DailyReview(
        user_id=current_user.id,
        ai_summary="Placeholder AI Summary: You had a good day, but forgot your umbrella.",
        ai_tip="Keep an umbrella in your bag on Monday mornings."
    )
    
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    return new_review
