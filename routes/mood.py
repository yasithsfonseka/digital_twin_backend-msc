# backend/routes/mood.py
from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional

router = APIRouter()

class MoodLogPayload(BaseModel):
    user_id: str
    mood_score: int   # 1–10
    stress_score: int # 1–10
    diary_text: Optional[str] = None

class MoodLogResponse(BaseModel):
    sentiment: float  # >0 positive, <0 negative

@router.post("/log", response_model=MoodLogResponse)
async def log_mood(payload: MoodLogPayload):
    """
    Stores a mood log and returns diary sentiment.
    Replace the sentiment logic with your trained model later.
    """
    text = payload.diary_text or ""

    # Very simple dummy sentiment: positive if contains "good", negative otherwise
    # TODO: replace with your actual ML model
    sentiment_score = 1.0 if "good" in text.lower() else -1.0

    # Here you can also save to DB or CSV if needed for research
    # e.g. append to a file or database

    return MoodLogResponse(sentiment=sentiment_score)