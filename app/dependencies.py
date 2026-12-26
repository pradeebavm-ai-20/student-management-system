from app.database import SessionLocal


def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

from fastapi import Depends, HTTPException, status
#from fastapi.security import OAuth2PasswordBearer#
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models.model import User
from app.security.security import verify_access_token


#oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")#

oauth2_scheme = HTTPBearer()


def get_current_user(
    #token: str = Depends(oauth2_scheme)#
    credentials = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):

    payload = verify_access_token(credentials.credentials)

    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"}
        )

    user_id = payload.get("sub")

    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload"
        )

    user = db.query(User).filter(User.id == int(user_id)).first()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found"
        )

    return user        