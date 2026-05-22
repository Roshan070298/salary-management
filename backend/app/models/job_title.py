from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.db import Base


class JobTitle(Base):
    __tablename__ = "job_titles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(150), nullable=False, unique=True)

    employees: Mapped[list["Employee"]] = relationship("Employee", back_populates="job_title")