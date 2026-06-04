from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal, Journal
from schemas import JournalCreate

from services.emotion_service import detect_emotion
from services.suggestion_service import get_suggestion
from services.dependencies import get_current_user

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/journals")
def create_journal(
    journal: JournalCreate,
    db: Session = Depends(get_db),
    current_user: int = Depends(get_current_user),
):

    emotion = detect_emotion(journal.content)

    suggestion = get_suggestion(emotion)

    new_journal = Journal(
        user_id=current_user,
        title=journal.title,
        content=journal.content,
        emotion=emotion
    )

    db.add(new_journal)
    db.commit()
    db.refresh(new_journal)

    return {
        "message": "Journal created successfully",
        "journal_id": new_journal.id,
        "emotion": emotion,
        "suggestion": suggestion
    }


@router.get("/journals")
def get_journals(
    db: Session = Depends(get_db),
    current_user: int = Depends(get_current_user)
):

    journals = db.query(Journal).filter(
        Journal.user_id == current_user
    ).all()

    return journals


@router.delete("/journals/{journal_id}")
def delete_journal(
    journal_id: int,
    db: Session = Depends(get_db),
    current_user: int = Depends(get_current_user)
):

    journal = db.query(Journal).filter(
        Journal.id == journal_id,
        Journal.user_id == current_user
    ).first()

    if not journal:
        raise HTTPException(
            status_code=404,
            detail="Journal not found"
        )

    db.delete(journal)
    db.commit()

    return {
        "message": "Journal deleted successfully"
    }