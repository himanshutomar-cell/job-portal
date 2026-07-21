from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.auth import get_current_admin, get_current_user

router = APIRouter(       
    prefix="/jobs",                  # every endpoints starts with (/jobs)
    tags=["Jobs"]
)


# Admin = create jobs

@router.post("/", response_model=schemas.JobOut, status_code=status.HTTP_201_CREATED)
def create_job(                                                       # contain JSON data from client
    job: schemas.JobCreate,                                           # add a session
    db: Session = Depends(get_db),                                    # get data after dependency 
    current_admin: models.User = Depends(get_current_admin)
):
    new_job = models.Job(
        title=job.title,
        company=job.company,
        location=job.location,
        description=job.description,
        salary=job.salary,
        admin_id=current_admin.id
    )

    db.add(new_job)
    db.commit()
    db.refresh(new_job)

    return new_job


# All loged in users : view all jobs

@router.get("/", response_model=list[schemas.JobOut])
def get_all_jobs(
    db: Session = Depends(get_db)
):
    jobs = db.query(models.Job).order_by(models.Job.id.desc()).all()           # accesed by all logged in user
    return jobs


# View single job

@router.get("/{job_id}", response_model=schemas.JobOut)
def get_single_job(
    job_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    job = db.query(models.Job).filter(models.Job.id == job_id).first()       # logged in user fetch a single user

    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )

    return job


# Admin = Each admin sees only their own jobs.

@router.get("/admin/my-jobs", response_model=list[schemas.JobOut])
def get_admin_jobs(
    db: Session = Depends(get_db),
    current_admin: models.User = Depends(get_current_admin)
):
    jobs = (
        db.query(models.Job)
        .filter(models.Job.admin_id == current_admin.id)
        .order_by(models.Job.id.desc())
        .all()
    )

    return jobs


# Update jobs =  Admin update the job, admins can edit only jobs they created.

@router.put("/{job_id}", response_model=schemas.JobOut)
def update_job(
    job_id: int,
    job_data: schemas.JobUpdate,
    db: Session = Depends(get_db),
    current_admin: models.User = Depends(get_current_admin)
):
    job = db.query(models.Job).filter(models.Job.id == job_id).first()

    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )

    if job.admin_id != current_admin.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can update only your own jobs"
        )

    update_data = job_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(job, key, value)

    db.commit()
    db.refresh(job)

    return job


# Delete job = Admin delete the job, admins can delete only jobs they created.

@router.delete("/{job_id}")
def delete_job(
    job_id: int,
    db: Session = Depends(get_db),
    current_admin: models.User = Depends(get_current_admin)
):
    job = db.query(models.Job).filter(models.Job.id == job_id).first()

    if not job:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Job not found"
        )

    if job.admin_id != current_admin.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can delete only your own jobs"
        )

    db.delete(job)
    db.commit()

    return {"message": "Job deleted successfully"}