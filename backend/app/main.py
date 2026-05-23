from fastapi import FastAPI
from app.routers import country_router, department_router, job_title_router, employee_router, insights_router

app = FastAPI()
app.include_router(country_router)
app.include_router(department_router)
app.include_router(job_title_router)
app.include_router(employee_router)
app.include_router(insights_router)