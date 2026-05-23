from fastapi import FastAPI
from app.routers import country_router, department_router

app = FastAPI()
app.include_router(country_router)
app.include_router(department_router)