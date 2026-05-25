from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import country_router, department_router, job_title_router, employee_router, insights_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173",
                   "https://salary-management-vw5p.onrender.com"
                   ],  # Vite's default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(country_router)
app.include_router(department_router)
app.include_router(job_title_router)
app.include_router(employee_router)
app.include_router(insights_router)