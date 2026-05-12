# backend/routes/questionnaire.py
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

class QuestionnairePayload(BaseModel):
    user_id: str
    self_esteem: int
    attitude_ai: int
    self_reflection: int
    stress: int

@router.post("/questionnaire")
async def save_questionnaire(payload: QuestionnairePayload):
    # For now just echo back; later you can store in DB
    return {"status": "ok", "saved_for": payload.user_id}