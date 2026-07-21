from fastapi import FastAPI

from app.database import Base, engine             # Base is the parent class for all SQLAlchemy models.
from app.routers import user, job, application                      # engine connects SQLAlchemy with PostgreSQL
from app import models
from fastapi.middleware.cors import CORSMiddleware

# Create all database tables
Base.metadata.create_all(bind=engine)                       

# Create FastAPI application
app = FastAPI(title="Student Job Portal API")      # this title appear on swagger

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register all routers = This connects your user APIs with the main application.
app.include_router(user.router)
app.include_router(job.router)
app.include_router(application.router)


# it create (GET) endpoint
@app.get("/")
def root():
    return {
        "message": "Student Job Portal API is running"
    }



 # main.py -> create fastapi app -> import DB connections -> load SQLAlchemy models -> create DB tables ->
 # register user routes -> start api -> user send request -> user.py handle the requests
