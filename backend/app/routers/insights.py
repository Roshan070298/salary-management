from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.db import get_db
from app.models import Employee, Country, Department, JobTitle

router = APIRouter(prefix="/insights", tags=["Insights"])


@router.get("/country/{country_id}/salary-stats")
def salary_stats_by_country(country_id: int, db: Session = Depends(get_db)):
    # Check country exists first
    country = db.query(Country).filter(Country.id == country_id).first()
    if not country:
        raise HTTPException(status_code=404, detail="Country not found")

    result = db.query(
        func.min(Employee.salary).label("min_salary"),
        func.max(Employee.salary).label("max_salary"),
        func.avg(Employee.salary).label("avg_salary"),
        func.count(Employee.id).label("headcount")
    ).filter(Employee.country_id == country_id).first()

    return {
        "min_salary": result.min_salary,
        "max_salary": result.max_salary,
        "avg_salary": round(result.avg_salary, 2) if result.avg_salary else None,
        "headcount": result.headcount
    }


@router.get("/country/{country_id}/job-title/{job_title_id}/avg-salary")
def avg_salary_by_job_title_and_country(country_id: int, job_title_id: int, db: Session = Depends(get_db)):
    result = db.query(
        func.avg(Employee.salary).label("avg_salary")
    ).filter(
        Employee.country_id == country_id,
        Employee.job_title_id == job_title_id
    ).first()

    return {
        "avg_salary": round(result.avg_salary, 2) if result.avg_salary else 0
    }


@router.get("/headcount-by-country")
def headcount_by_country(db: Session = Depends(get_db)):
    results = db.query(
        Country.name.label("country"),
        func.count(Employee.id).label("headcount")
    ).join(Employee, Employee.country_id == Country.id)\
     .group_by(Country.name)\
     .order_by(func.count(Employee.id).desc())\
     .all()

    return [{"country": r.country, "headcount": r.headcount} for r in results]


@router.get("/department-salary-stats")
def department_salary_stats(db: Session = Depends(get_db)):
    results = db.query(
        Department.name.label("department"),
        func.min(Employee.salary).label("min_salary"),
        func.max(Employee.salary).label("max_salary"),
        func.avg(Employee.salary).label("avg_salary"),
        func.count(Employee.id).label("headcount")
    ).join(Employee, Employee.department_id == Department.id)\
     .group_by(Department.name)\
     .all()

    return [
        {
            "department": r.department,
            "min_salary": r.min_salary,
            "max_salary": r.max_salary,
            "avg_salary": round(r.avg_salary, 2),
            "headcount": r.headcount
        }
        for r in results
    ]


@router.get("/top-earners")
def top_earners(db: Session = Depends(get_db)):
    results = db.query(Employee)\
        .order_by(Employee.salary.desc())\
        .limit(10)\
        .all()
    return [
        {
            "id": e.id,
            "full_name": e.full_name,
            "salary": e.salary,
            "job_title_id": e.job_title_id,
            "department_id": e.department_id
        }
        for e in results
    ]