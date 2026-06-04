from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import SessionLocal, EmotionLog
from services.emotion_service import detect_emotion
from schemas import EmotionRequest

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/detect-emotion")
def emotion_api(
    request: EmotionRequest,
    db: Session = Depends(get_db)
):

    emotion = detect_emotion(request.text)

    log = EmotionLog(
        text=request.text,
        emotion=emotion
    )

    db.add(log)
    db.commit()
    db.refresh(log)

    return {
        "text": request.text,
        "emotion": emotion,
        "saved": True,
        "log_id": log.id
    }


@router.get("/emotion-history")
def get_emotion_history(
    db: Session = Depends(get_db)
):

    logs = db.query(EmotionLog).all()

    return logs


@router.get("/emotion-stats")
def get_emotion_stats(
    db: Session = Depends(get_db)
):

    logs = db.query(EmotionLog).all()

    stats = {
        "happy": 0,
        "sad": 0,
        "angry": 0,
        "love": 0,
        "neutral": 0
    }

    for log in logs:
        if log.emotion in stats:
            stats[log.emotion] += 1

    return stats