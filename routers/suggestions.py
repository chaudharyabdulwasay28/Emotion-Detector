from fastapi import APIRouter

from services.suggestion_service import get_suggestion

router = APIRouter()


@router.get("/suggestion/{emotion}")
def suggestion_api(emotion: str):

    suggestion = get_suggestion(emotion)

    return {
        "emotion": emotion,
        "suggestion": suggestion
    }