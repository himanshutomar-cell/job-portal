# this file is responsible for handling all application related operations, allows student to apply for jobs

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.auth import get_current_student, get_current_admin


router = APIRouter(                    # without (APIROUTER), all routes are written in (main.py)
    prefix="/applications",
    tags=["Applications"]
)


#  Student apply to job

@router.post(
    "/apply/{job_id}",
    response_model=schemas.ApplicationOut,
    status_code=status.HTTP_201_CREATED             # (201) meahs a new application is created successfully
)
def apply_to_job(
    job_id: int,
    db: Session = Depends(get_db),                   # fastapi automatically gives the DB session
    current_student: models.User = Depends(get_current_student)
):

    # Check job exists
    job = (
        db.query(models.Job)
        .filter(models.Job.id == job_id)
        .first()
    )

    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )


    # Check duplicate application = check if the same student applied for same job before
    existing_application = (
        db.query(models.Application)
        .filter(
            models.Application.job_id == job_id,
            models.Application.student_id == current_student.id
        )
        .first()
    )


    if existing_application:
        raise HTTPException(
            status_code=400,
            detail="You have already applied for this job"
        )


    # Create application
    application = models.Application(
        student_id=current_student.id,
        job_id=job_id,
        status="applied"
    )


    db.add(application)                # save into DB
    db.commit()                        # record is store permanentely
    db.refresh(application)


    return application



# show all the jobs in which the currentely logged in user is able to apply

@router.get(
    "/my",
    response_model=list[schemas.MyApplicationJobOut]
)
def get_my_applications(
    db: Session = Depends(get_db),
    current_student: models.User = Depends(get_current_student)
):

    applications = (
        db.query(models.Application, models.Job)                  # join (application) and (job) table
        .join(
            models.Job,
            models.Application.job_id == models.Job.id
        )
        .filter(
            models.Application.student_id == current_student.id
        )
        .order_by(
            models.Application.id.desc()
        )
        .all()                         # fetch all matching records
    )


    result = []

    for application, job in applications:
        result.append(
            {
                "application_id": application.id,
                "status": application.status,
                "applied_at": application.applied_at,
                "job_id": job.id,
                "title": job.title,
                "company": job.company,
                "location": job.location
            }
        )


    return result



# Admin view all applicants of that job

@router.get(
    "/job/{job_id}/applicants",
    response_model=list[schemas.ApplicantInfo]
)
def get_job_applicants(
    job_id: int,
    db: Session = Depends(get_db),
    current_admin: models.User = Depends(get_current_admin)
):

# check wheather the job exixts
    job = (                                
        db.query(models.Job)
        .filter(models.Job.id == job_id)
        .first()
    )


    if not job:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )


    # Check job ownership = every job has an adminID 
    if job.admin_id != current_admin.id:
        raise HTTPException(
            status_code=403,
            detail="You can view applicants only for your own jobs"
        )


    applications = (                                              # select (application) and (user) table
        db.query(models.Application, models.User)
        .join(                                                    # join (application) and (user) table
            models.User,
            models.Application.student_id == models.User.id
        )
        .filter(
            models.Application.job_id == job_id
        )
        .all()
    )


    result = []

    for application, student in applications:
        result.append(
            {
                "id": student.id,
                "full_name": student.full_name,
                "email": student.email,
                "status": application.status,
                "applied_at": application.applied_at
            }
        )


    return result