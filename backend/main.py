from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.sessions import SessionMiddleware

from config import settings
from database import engine, Base
import models

from routers import (
    auth, items, locations, reminders, habits, daily_review, ai
)

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="MindKeep API",
    description="Backend API for MindKeep AI Memory Assistant",
    version="0.1.0"
)

# CORS middleware for testing
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Add session middleware for simple session cookie auth
app.add_middleware(
    SessionMiddleware, 
    secret_key=settings.SECRET_KEY,
    session_cookie="mindkeep_session",
    max_age=14 * 24 * 60 * 60 # 14 days
)

# Include Routers
app.include_router(auth.router, prefix="/api/v1")
app.include_router(items.router, prefix="/api/v1")
app.include_router(locations.router, prefix="/api/v1")
app.include_router(reminders.router, prefix="/api/v1")
app.include_router(habits.router, prefix="/api/v1")
app.include_router(daily_review.router, prefix="/api/v1")
app.include_router(ai.router, prefix="/api/v1")

@app.get("/")
def read_root():
    return {"message": "Welcome to MindKeep API. Visit /docs for documentation."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
