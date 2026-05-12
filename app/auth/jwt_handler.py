from jose import jwt, JWTError
from fastapi import HTTPException
from app.config import JWT_SECRET, JWT_ALGORITHM


def create_token(user_id: str):
    payload = {"user_id": user_id}

    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)


def verify_token(token: str):
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])

        return payload

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
