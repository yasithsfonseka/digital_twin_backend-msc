from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import MoodLog, EmotionLog, get_db
import numpy as np

router = APIRouter()

@router.get("/weekly/{user_id}")
def weekly_summary(user_id: str, db: Session = Depends(get_db)):
    mood_logs = db.query(MoodLog).filter(MoodLog.user_id == user_id).order_by(MoodLog.timestamp.desc()).limit(7).all()
    emotion_logs = db.query(EmotionLog).filter(EmotionLog.user_id == user_id).order_by(EmotionLog.timestamp.desc()).limit(7).all()

    if not mood_logs:
        return {"summary": "No data available yet. Please log your mood daily."}

    avg_stress = round(np.mean([l.stress_score for l in mood_logs]), 2)
    avg_mood = round(np.mean([l.mood_score for l in mood_logs]), 2)
    avg_sentiment = round(np.mean([l.sentiment_score or 0 for l in mood_logs]), 3)
    avg_happy = round(np.mean([l.happy for l in emotion_logs]), 3) if emotion_logs else None

    # Return numeric summary; frontend sends this to WebLLM for narrative
    return {
        "avg_stress": avg_stress,
        "avg_mood": avg_mood,
        "avg_sentiment": avg_sentiment,
        "avg_happy_emotion": avg_happy,
        "days_logged": len(mood_logs),
        "prompt_hint": (
            f"The user logged mood for {len(mood_logs)} days. "
            f"Average mood: {avg_mood}/10, average stress: {avg_stress}/10, "
            f"average diary sentiment: {avg_sentiment} (-1 negative to +1 positive). "
            f"Happiness from facial expression: {avg_happy}. "
            "In 4-5 friendly, non-clinical bullet points, reflect their week patterns and offer gentle suggestions."
        )
    }
