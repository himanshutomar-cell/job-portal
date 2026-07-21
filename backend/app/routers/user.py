# user.py = it call the API endpoints
# It receives HTTP requests from the client, validates the data, communicates with the database, 
# performs business logic, and returns a response.

from fastapi import APIRouter, Depends, HTTPException, status          # (HTTPException) is use to return an error
from sqlalchemy.orm import Session

from app.database import get_db                                        # get_db() creates and closes the database session automatically.
from app import models, schemas
from app.utils.security import hash_password, verify_password
from app.auth import create_access_token, get_current_user

router = APIRouter(                                                    # every endpoint starts with (/users)
    prefix="/users",
    tags=["Users"]
)


@router.post(                                                          # now it becomes after registration (/users/register)
    "/register",
    response_model=schemas.UserOut,
    status_code=status.HTTP_201_CREATED
)
def register_user(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):
    # Check if email already exists
    existing_user = (
        db.query(models.User)
        .filter(models.User.email == user.email)
        .first()
    )

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Validate role
    if user.role not in ["student", "admin"]:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Role must be either 'student' or 'admin'"
        )

    # Hash password
    hashed_password = hash_password(user.password)

    # Create user object
    new_user = models.User(
        full_name=user.full_name,
        email=user.email,
        password_hash=hashed_password,
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router.post(
    "/login",
    response_model=schemas.Token                # it send the token to fastapi
)
def login_user(                                 # when a user login then this function is called
    user_credentials: schemas.UserLogin,
    db: Session = Depends(get_db)
):
    user = (
        db.query(models.User)
        .filter(models.User.email == user_credentials.email)
        .first()                                                     # return first matching record
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    if not verify_password(
        user_credentials.password,
        user.password_hash
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        data={
            "user_id": user.id,
            "role": user.role
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

# this function shows the current authenticated user

@router.get(                                        # create a GET api endpoint
    "/me",
    response_model=schemas.UserOut                  # return the data and save required fields
)
def get_logged_in_user(
    current_user: models.User = Depends(get_current_user)   
):
    return current_user




# Client -> user login -> find user -> verify password -> generate JWT token -> return token    