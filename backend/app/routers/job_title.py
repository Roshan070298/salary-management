from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db import get_db
from app.models import JobTitle
from app.schemas import JobTitleCreate, JobTitleUpdate, JobTitleResponse

router = APIRouter(prefix="/job-titles", tags=["Job Titles"])


@router.post("", response_model=JobTitleResponse, status_code=status.HTTP_201_CREATED)
def create_job_title(payload: JobTitleCreate, db: Session = Depends(get_db)):
    existing = db.query(JobTitle).filter(JobTitle.name == payload.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Job title already exists")
    job_title = JobTitle(**payload.model_dump())
    db.add(job_title)
    db.commit()
    db.refresh(job_title)
    return job_title


@router.get("", response_model=list[JobTitleResponse])
def get_all_job_titles(db: Session = Depends(get_db)):
    return db.query(JobTitle).all()


@router.get("/{job_title_id}", response_model=JobTitleResponse)
def get_job_title(job_title_id: int, db: Session = Depends(get_db)):
    job_title = db.query(JobTitle).filter(JobTitle.id == job_title_id).first()
    if not job_title:
        raise HTTPException(status_code=404, detail="Job title not found")
    return job_title


@router.patch("/{job_title_id}", response_model=JobTitleResponse)
def update_job_title(job_title_id: int, payload: JobTitleUpdate, db: Session = Depends(get_db)):
    job_title = db.query(JobTitle).filter(JobTitle.id == job_title_id).first()
    if not job_title:
        raise HTTPException(status_code=404, detail="Job title not found")
    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(job_title, field, value)
    db.commit()
    db.refresh(job_title)
    return job_title


@router.delete("/{job_title_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_job_title(job_title_id: int, db: Session = Depends(get_db)):
    job_title = db.query(JobTitle).filter(JobTitle.id == job_title_id).first()
    if not job_title:
        raise HTTPException(status_code=404, detail="Job title not found")
    db.delete(job_title)
    db.commit()