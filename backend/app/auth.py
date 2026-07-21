# auth.py = it is use for authentication means verifying the identity of user, it creates the JWT token when a user login

from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from app.config import SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
from app.database import get_db
from app import models

security = HTTPBearer()        # it is use to read and validate the header of JWT token automatically
                               # (HTTPAuthorizationCredentials) it convert the ectracted header in (HTTPAuthorizationCredentials) this object for which is easy to read and understand
from app.config import (
    SECRET_KEY,
    ALGORITHM,
    ACCESS_TOKEN_EXPIRE_MINUTES,
)


def create_access_token(data: dict) -> str:                  # create a function that accepts a dictionary
    to_encode = data.copy()                                  # copy the data because we do not want to modify the original dict.

    expire = datetime.now(timezone.utc) + timedelta(         # calculate the expire time
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )
    to_encode.update({"exp": expire})                         # it tell the server that token is expired

    encoded_jwt = jwt.encode(                                 # create/generate the token
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )

    return encoded_jwt                                        # return the token


def get_current_user(                                                 # this function handle authentication, it verify JWT
    credentials: HTTPAuthorizationCredentials = Depends(security),    # it take header from JWT and starts to verify
    db: Session = Depends(get_db)
):
    token = credentials.credentials

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired token"
    )

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("user_id")                           # payloads contain user's data

        if user_id is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user = (
        db.query(models.User)
        .filter(models.User.id == user_id)
        .first()
    )

    if user is None:
        raise credentials_exception

    return user


def get_current_admin(                                          # handle authentication for admin, use (get_current_user) function to verify user's role is admin or not
    current_user: models.User = Depends(get_current_user)
):
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admin can perform this action"
        )

    return current_user


def get_current_student(                                       # handle authentication for student, use (get_current_user) function to verify user's role is student or not
    current_user: models.User = Depends(get_current_user)
):
    if current_user.role != "student":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only student can perform this action"
        )

    return current_user    



# JWT has three parts = header(algorithm information), payload(user data), signature