# A Model is a Python class that represents a table in your database
# by the use of model we do not need to write whole sql code for creating table for each object, we only write this
# (class User(Base)) and the table is inherited from base class for each object 

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.sql import func                                                  # import the SQL function
from app.database import Base
from sqlalchemy.orm import relationship                                          # by relationship, tables are connected to each other

class User(Base):                                                                # represents the users table in PostgreSQL.
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)                              # store password in encrypted form which is non human readable form
    role = Column(String, nullable=False)                                       # there are 2 roles student or admin
    created_at = Column(DateTime(timezone=True), server_default=func.now())     # (func.now) is use to store the current time
    
    # Jobs posted by this admin
    jobs = relationship(
        "Job",
        back_populates="admin",
        cascade="all, delete"
    )

    # Applications submitted by this student
    applications = relationship(
        "Application",
        back_populates="student",
        cascade="all, delete"
    )

class Job(Base):                                                                # represent the (job) table in Postgres
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    company = Column(String, nullable=False)
    location = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    salary = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
   
    admin_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    admin = relationship("User", back_populates="jobs")                      # (job) and (application) relationship
    
    applications = relationship(                                             # 1 job has multiple relationships
        "Application",
        back_populates="job",
        cascade="all, delete"                                                # when we delete jobs then its all applications are also deleted auto..
    )
    


class Application(Base):                                                      # represent (application) table in postgres
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    status = Column(String, default="applied")
    applied_at = Column(DateTime(timezone=True), server_default=func.now())

    student_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    job_id = Column(Integer, ForeignKey("jobs.id"), nullable=False)

    student = relationship("User", back_populates="applications")
    job = relationship("Job", back_populates="applications")                 # access the job directely from application

