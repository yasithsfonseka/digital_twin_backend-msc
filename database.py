from sqlalchemy import create_engine, Column, String, Float, Integer, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

DATABASE_URL = "sqlite:///./digital_twin.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True, index=True)  # e.g. P01

class MoodLog(Base):
    __tablename__ = "mood_logs"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String, index=True)
    mood_score = Column(Float)        # 1-10
    stress_score = Column(Float)      # 1-10
    diary_text = Column(Text)
    sentiment_score = Column(Float)   # computed by NLP
    timestamp = Column(DateTime, default=datetime.utcnow)

class EmotionLog(Base):
    __tablename__ = "emotion_logs"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String, index=True)
    happy = Column(Float)
    sad = Column(Float)
    angry = Column(Float)
    neutral = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)

class Questionnaire(Base):
    __tablename__ = "questionnaires"
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(String, index=True)
    stage = Column(String)            # "pre" or "post"
    self_esteem = Column(Float)
    ai_attitude = Column(Float)
    self_reflection_need = Column(Float)
    perceived_stress = Column(Float)
    timestamp = Column(DateTime, default=datetime.utcnow)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

Base.metadata.create_all(bind=engine)
