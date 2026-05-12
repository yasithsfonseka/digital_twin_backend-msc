from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class LoginRequest(BaseModel):
    user_id: str

class AuthResponse(BaseModel):
    user_id: str
    token: str

@router.post("/login", response_model=AuthResponse)
async def login(req: LoginRequest):
    uid = req.user_id.strip().upper()
    if not uid:
        raise HTTPException(status_code=400, detail="Missing user_id")
    token = f"token-{uid}"
    return AuthResponse(user_id=uid, token=token)

class RegisterRequest(BaseModel):
    user_id: str

@router.post("/register", response_model=AuthResponse)
async def register(req: RegisterRequest):
    uid = req.user_id.strip().upper()
    if not uid:
        raise HTTPException(status_code=400, detail="Missing user_id")
    token = f"token-{uid}"
    return AuthResponse(user_id=uid, token=token)