from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import auth, mood, emotion, prediction, summary, questionnaire  # add questionnaire

app = FastAPI(title="AI Digital Twin API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

from routes import auth
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(mood.router, prefix="/mood", tags=["Mood"])
app.include_router(emotion.router, prefix="/emotion", tags=["Emotion"])
app.include_router(prediction.router, prefix="/prediction", tags=["Prediction"])
app.include_router(summary.router, prefix="/summary", tags=["Summary"])
app.include_router(questionnaire.router, tags=["Questionnaire"])  # <— no prefix
# That means the full path is exactly POST /questionnaire

@app.get("/")
def root():
    return {"message": "AI Digital Twin Backend Running"}