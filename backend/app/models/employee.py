from datetime import datetime
from sqlalchemy import String, Integer, Float, DateTime, ForeignKey, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db import Base


class Employee(Base):
    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    # Identity
    first_name: Mapped[str] = mapped_column(String(100), nullable=False)
    last_name: Mapped[str] = mapped_column(String(100), nullable=False)
    full_name: Mapped[str] = mapped_column(String(200), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)

    # Foreign Keys
    country_id: Mapped[int] = mapped_column(Integer, ForeignKey("countries.id"), nullable=False)
    department_id: Mapped[int] = mapped_column(Integer, ForeignKey("departments.id"), nullable=False)
    job_title_id: Mapped[int] = mapped_column(Integer, ForeignKey("job_titles.id"), nullable=False)

    # Relationships
    country: Mapped["Country"] = relationship("Country", back_populates="employees")
    department: Mapped["Department"] = relationship("Department", back_populates="employees")
    job_title: Mapped["JobTitle"] = relationship("JobTitle", back_populates="employees")

    # Compensation
    salary: Mapped[float] = mapped_column(Float, nullable=False)
    currency: Mapped[str] = mapped_column(String(10), nullable=False, default="USD")

    # Employment
    employment_type: Mapped[str] = mapped_column(String(50), nullable=False, default="Full-time")
    hire_date: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    city: Mapped[str] = mapped_column(String(100), nullable=False)

    # Audit
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    # Indexes for insight queries
    __table_args__ = (
        Index("ix_employees_country_salary", "country_id", "salary"),
        Index("ix_employees_country_jobtitle", "country_id", "job_title_id"),
        Index("ix_employees_department", "department_id"),
        Index("ix_employees_full_name", "full_name"),
    )