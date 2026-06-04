import jwt
from fastapi import HTTPException

SECRET_KEY = "emotion_secret_key"


def verify_token(token: str):

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=["HS256"]
        )

        return payload

    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )


def get_user_id_from_token(token: str):

    payload = verify_token(token)

    return payload["user_id"]