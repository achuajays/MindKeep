import json
import logging
from groq import Groq
from config import settings

logger = logging.getLogger(__name__)

# Initialize Groq client
client = Groq(api_key=settings.GROQ_API_KEY)
MODEL_NAME = "llama-3.3-70b-versatile" # Using a supported Groq model, scout might not be directly available, fallback to versatile for now.

async def predict_forgotten_items(user_context: dict) -> dict:
    """Predict what items a user might forget based on context."""
    prompt = f"""
    You are an AI memory assistant. Given the user's context, predict 1-3 items they might have forgotten.
    Context:
    - Current Location: {user_context.get('location', 'Unknown')}
    - Action: {user_context.get('action', 'Leaving')}
    - Time: {user_context.get('time', 'Unknown')}
    - Weather: {user_context.get('weather', 'Clear')}
    - Known Items: {user_context.get('items', [])}
    
    Return ONLY a JSON object with a single key "forgotten_items" which is a list of strings.
    """
    try:
        completion = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": "You output JSON only."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(completion.choices[0].message.content)
    except Exception as e:
        logger.error(f"Groq API Error: {e}")
        return {"forgotten_items": []}

async def suggest_items_for_context(location: str, time: str, weather: str) -> list:
    """Suggest items to carry based on context."""
    # Simplified for plan, would be similar to above
    pass

async def generate_daily_review(activities: list) -> dict:
    """Summarize today's activity and provide an AI memory tip."""
    # Simplified for plan
    pass

async def detect_habits(activity_log: list) -> list:
    """Analyze patterns in user behavior and return detected habits."""
    # Simplified for plan
    pass

async def parse_voice_input(text: str) -> dict:
    """Extract items, reminders, and locations from natural language."""
    # Simplified for plan
    pass

async def suggest_grocery_items(purchase_history: list, location: str) -> list:
    """Based on purchase history, suggest what to buy."""
    # Simplified for plan
    pass
