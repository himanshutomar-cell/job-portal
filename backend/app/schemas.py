# schemas.py → Defines how data enters and leaves your API.
# The client never talks directly to the database. Every request and response goes through the schemas.

from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime



# USER SCHEMAS

class UserCreate(BaseModel):                # This schema is used when a new user registers.
    full_name: str
    email: EmailStr
    password: str
    role: str   # student or admin


class UserLogin(BaseModel):                # Used only during login.
    email: EmailStr
    password: str


class UserOut(BaseModel):                 # This schema is used when user send the data back to the client
    id: int
    full_name: str
    email: EmailStr
    role: str
    created_at: datetime

    class Config:                        # pydantic assume that the data will come in dictionary form but data come 
        from_attributes = True           # in SQLAlchemy form that is not read by pydantic so (attribute) convert that
                                         # data into a dictionary form


# TOKEN SCHEMAS

class Token(BaseModel):                  # After a successful login, your API returns a JWT token.
    access_token: str
    token_type: str


class TokenData(BaseModel):              # After decoding a JWT token, you usually extract the user's ID.
    user_id: int | None = None           # give the user id and no id is present then give (None)
    role: str | None = None


# JOB SCHEMAS

class JobCreate(BaseModel):
    title: str
    company: str
    location: str
    description: str
    salary: Optional[str] = None


class JobUpdate(BaseModel):
    title: Optional[str] = None
    company: Optional[str] = None
    location: Optional[str] = None
    description: Optional[str] = None
    salary: Optional[str] = None


class JobOut(BaseModel):
    id: int
    title: str
    company: str
    location: str
    description: str
    salary: Optional[str] = None
    admin_id: int
    created_at: datetime

    class Config:
        from_attributes = True


# APPLICATION SCHEMAS 

class ApplicationOut(BaseModel):
    id: int
    student_id: int
    job_id: int
    status: str
    applied_at: datetime

    class Config:
        from_attributes = True


class ApplicantInfo(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    status: str
    applied_at: datetime


class MyApplicationJobOut(BaseModel):
    application_id: int
    status: str
    applied_at: datetime
    job_id: int
    title: str
    company: str
    location: str



# flow of schemas 
# step1 = Client sends data
# step2 = UserCreate validates it
# step3 = FastAPI hashes the password
# step4 = Create SQLAlchemy model
# step5 = Save to PostgreSQL
# step6 = Return response using UserOut