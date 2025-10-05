from datetime import datetime, timezone, timedelta
from jose import jwt, JWTError
from app.core.config import settings
from typing import Any


def create_token(data: dict, expire_minutes: int = 30) -> str:
    to_encode: dict = data.copy()
    expire: datetime = datetime.now(timezone.utc) + timedelta(minutes=expire_minutes)
    to_encode['exp'] = expire
    return jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        settings.JWT_ALGORITHM
    )


def verify_token(token: str) -> dict[str, Any] | None:
    try:
        payload: dict[str, Any] = jwt.decode(
            token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM]
        )
        return payload
    except JWTError:
        return None