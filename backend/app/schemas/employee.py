from pydantic import BaseModel, EmailStr
from datetime import datetime


class EmployeeCreate(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    country_id: int
    department_id: int
    job_title_id: int
    salary: float
    currency: str = "USD"
    employment_type: str = "Full-time"
    hire_date: datetime
    city: str


class EmployeeUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: EmailStr | None = None
    country_id: int | None = None
    department_id: int | None = None
    job_title_id: int | None = None
    salary: float | None = None
    currency: str | None = None
    employment_type: str | None = None
    hire_date: datetime | None = None
    city: str | None = None


class EmployeeResponse(BaseModel):
    id: int
    first_name: str
    last_name: str
    full_name: str
    email: str
    country_id: int
    department_id: int
    job_title_id: int
    salary: float
    currency: str
    employment_type: str
    hire_date: datetime
    city: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class PaginatedEmployeeResponse(BaseModel):
    items: list[EmployeeResponse]
    total: int
    page: int
    page_size: int