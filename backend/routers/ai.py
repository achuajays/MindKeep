from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from database import get_db
import models
from utils.deps import get_current_user
from services.ai_service import (
    predict_forgotten_items, suggest_items_for_context,
    parse_voice_input, suggest_grocery_items
)

router = APIRouter(
    prefix="/ai",
    tags=["AI Features"],
    dependencies=[Depends(get_current_user)]
)

class ContextRequest(BaseModel):
    location: str
    action: str
    time: str
    weather: str = "Clear"

class VoiceInputRequest(BaseModel):
    text: str

class GrocerySuggestRequest(BaseModel):
    location: str

@router.post("/predict-forgotten")
async def api_predict_forgotten(req: ContextRequest, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    """Predict forgotten items based on context."""
    # Get user's items
    user_items = [item.name for item in db.query(models.Item).filter(models.Item.user_id == current_user.id).all()]
    
    context = req.model_dump()
    context["items"] = user_items
    
    predictions = await predict_forgotten_items(context)
    return predictions

@router.post("/suggest-items")
async def api_suggest_items(req: ContextRequest):
    """Suggest items to carry based on context."""
    suggestions = await suggest_items_for_context(req.location, req.time, req.weather)
    return {"suggested_items": suggestions or ["Laptop", "Charger"]}

@router.post("/voice-input")
async def api_voice_input(req: VoiceInputRequest):
    """Process voice text input to extract items/reminders."""
    parsed = await parse_voice_input(req.text)
    return parsed or {"extracted_items": [], "extracted_reminders": []}

@router.post("/grocery-suggest")
async def api_grocery_suggest(req: GrocerySuggestRequest):
    """Suggest grocery items near a store."""
    suggestions = await suggest_grocery_items([], req.location)
    return {"suggestions": suggestions or ["Milk", "Eggs", "Bread"]}
