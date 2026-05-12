from fastapi import APIRouter, UploadFile, File, Depends, Form
from sqlalchemy.orm import Session
from database import EmotionLog, get_db
from deepface import DeepFace
import numpy as np
import cv2

router = APIRouter()

@router.post("/analyze")
async def analyze_emotion(user_id: str = Form(...),
                           file: UploadFile = File(...),
                           db: Session = Depends(get_db)):
    contents = await file.read()
    nparr = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

    try:
        result = DeepFace.analyze(img, actions=["emotion"], enforce_detection=False)
        emotions = result[0]["emotion"]
        log = EmotionLog(
            user_id=user_id,
            happy=round(emotions.get("happy", 0) / 100, 3),
            sad=round(emotions.get("sad", 0) / 100, 3),
            angry=round(emotions.get("angry", 0) / 100, 3),
            neutral=round(emotions.get("neutral", 0) / 100, 3),
        )
        db.add(log)
        db.commit()
        return {"status": "analyzed", "emotions": log.__dict__}
    except Exception as e:
        return {"status": "error", "detail": str(e)}
