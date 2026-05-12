from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class StressPredictionRequest(BaseModel):
    user_id: str

class StressPredictionResponse(BaseModel):
    high_stress_prob: float
    high_stress_flag: int

@router.post("/stress", response_model=StressPredictionResponse)
async def predict_stress(req: StressPredictionRequest):
    uid = req.user_id.strip().upper()
    if not uid:
        raise HTTPException(status_code=400, detail="Missing user_id")

    # TODO: compute from real data; for now dummy rule
    last_char = uid[-1]
    is_high = last_char.isdigit() and int(last_char) % 2 == 1
    prob = 0.75 if is_high else 0.25
    flag = 1 if is_high else 0

    return StressPredictionResponse(
        high_stress_prob=prob,
        high_stress_flag=flag,
    )