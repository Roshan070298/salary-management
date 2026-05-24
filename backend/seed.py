import os
import sys
import random
import string
from datetime import datetime, timedelta
from sqlalchemy import text
from dotenv import load_dotenv

load_dotenv()

# Add backend/ to path so app imports work
sys.path.append(os.path.dirname(__file__))

from app.db import engine, SessionLocal
from app.models import Country, Department, JobTitle, Employee

# ── Config ────────────────────────────────────────────────────────────────────
TOTAL_EMPLOYEES = 10_000
BATCH_SIZE = 1_000

# ── Load name files ───────────────────────────────────────────────────────────
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')

def load_names(filename):
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, 'r') as f:
        return [line.strip() for line in f if line.strip()]

# ── Base data ─────────────────────────────────────────────────────────────────
COUNTRIES = [
    {"name": "United States", "code": "US"},
    {"name": "United Kingdom", "code": "GB"},
    {"name": "India", "code": "IN"},
    {"name": "Canada", "code": "CA"},
    {"name": "Australia", "code": "AU"},
    {"name": "Germany", "code": "DE"},
    {"name": "France", "code": "FR"},
    {"name": "Singapore", "code": "SG"},
    {"name": "United Arab Emirates", "code": "AE"},
    {"name": "Netherlands", "code": "NL"},
]

DEPARTMENTS = [
    "Engineering", "Product", "Design", "Marketing", "Sales",
    "Human Resources", "Finance", "Legal", "Operations", "Customer Success"
]

JOB_TITLES = [
    "Software Engineer", "Senior Software Engineer", "Staff Engineer",
    "Principal Engineer", "Engineering Manager", "Product Manager",
    "Senior Product Manager", "UX Designer", "UI Designer", "Product Designer",
    "Data Analyst", "Data Scientist", "DevOps Engineer", "QA Engineer",
    "Marketing Manager", "Sales Manager", "Account Executive", "HR Manager",
    "HR Business Partner", "Finance Manager", "Financial Analyst",
    "Legal Counsel", "Operations Manager", "Customer Success Manager",
    "Technical Lead"
]

CITIES_BY_COUNTRY = {
    "US": ["New York", "San Francisco", "Austin", "Seattle", "Chicago"],
    "GB": ["London", "Manchester", "Birmingham", "Edinburgh", "Bristol"],
    "IN": ["Mumbai", "Bangalore", "Delhi", "Hyderabad", "Pune"],
    "CA": ["Toronto", "Vancouver", "Montreal", "Calgary", "Ottawa"],
    "AU": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide"],
    "DE": ["Berlin", "Munich", "Hamburg", "Frankfurt", "Cologne"],
    "FR": ["Paris", "Lyon", "Marseille", "Toulouse", "Nice"],
    "SG": ["Singapore"],
    "AE": ["Dubai", "Abu Dhabi", "Sharjah"],
    "NL": ["Amsterdam", "Rotterdam", "The Hague", "Utrecht", "Eindhoven"],
}

SALARY_RANGE_BY_TITLE = {
    "Software Engineer": (70000, 120000),
    "Senior Software Engineer": (100000, 160000),
    "Staff Engineer": (140000, 200000),
    "Principal Engineer": (160000, 220000),
    "Engineering Manager": (140000, 200000),
    "Product Manager": (90000, 150000),
    "Senior Product Manager": (120000, 180000),
    "UX Designer": (70000, 120000),
    "UI Designer": (65000, 110000),
    "Product Designer": (80000, 130000),
    "Data Analyst": (65000, 110000),
    "Data Scientist": (90000, 150000),
    "DevOps Engineer": (90000, 150000),
    "QA Engineer": (60000, 100000),
    "Marketing Manager": (70000, 120000),
    "Sales Manager": (80000, 140000),
    "Account Executive": (60000, 110000),
    "HR Manager": (65000, 110000),
    "HR Business Partner": (60000, 100000),
    "Finance Manager": (80000, 140000),
    "Financial Analyst": (65000, 110000),
    "Legal Counsel": (90000, 160000),
    "Operations Manager": (70000, 120000),
    "Customer Success Manager": (65000, 110000),
    "Technical Lead": (130000, 190000),
}

EMPLOYMENT_TYPES = ["Full-time", "Part-time", "Contract"]
EMPLOYMENT_WEIGHTS = [0.8, 0.1, 0.1]  # 80% full-time


def random_email(first, last, index):
    """Generate unique email."""
    domains = ["gmail.com", "yahoo.com", "company.com", "outlook.com", "work.com"]
    domain = random.choice(domains)
    return f"{first.lower()}.{last.lower()}{index}@{domain}"


def random_hire_date():
    """Random hire date within last 10 years."""
    days_ago = random.randint(0, 365 * 10)
    return datetime.utcnow() - timedelta(days=days_ago)


def seed_base_data(db):
    """Insert countries, departments, job titles if not present."""
    print("Seeding base data...")

    # Countries
    for c in COUNTRIES:
        exists = db.query(Country).filter(Country.code == c["code"]).first()
        if not exists:
            db.add(Country(name=c["name"], code=c["code"]))
    db.commit()

    # Departments
    for name in DEPARTMENTS:
        exists = db.query(Department).filter(Department.name == name).first()
        if not exists:
            db.add(Department(name=name))
    db.commit()

    # Job Titles
    for name in JOB_TITLES:
        exists = db.query(JobTitle).filter(JobTitle.name == name).first()
        if not exists:
            db.add(JobTitle(name=name))
    db.commit()

    print("Base data seeded.")


def seed_employees(db, first_names, last_names):
    """Bulk insert 10,000 employees in batches."""
    print(f"Seeding {TOTAL_EMPLOYEES} employees in batches of {BATCH_SIZE}...")

    # Load IDs once — avoid repeated DB queries inside loop
    countries = db.query(Country).all()
    departments = db.query(Department).all()
    job_titles = db.query(JobTitle).all()

    # Clear existing employees for clean re-seed
    db.query(Employee).delete()
    db.commit()
    print("Cleared existing employees.")

    total_inserted = 0
    batch = []

    for i in range(TOTAL_EMPLOYEES):
        first = random.choice(first_names)
        last = random.choice(last_names)
        full_name = f"{first} {last}"
        email = random_email(first, last, i)

        country = random.choice(countries)
        department = random.choice(departments)
        job_title = random.choice(job_titles)

        city = random.choice(CITIES_BY_COUNTRY.get(country.code, ["Unknown"]))

        salary_min, salary_max = SALARY_RANGE_BY_TITLE.get(
            job_title.name, (50000, 100000)
        )
        salary = round(random.uniform(salary_min, salary_max), 2)

        employment_type = random.choices(
            EMPLOYMENT_TYPES,
            weights=EMPLOYMENT_WEIGHTS
        )[0]

        employee = Employee(
            first_name=first,
            last_name=last,
            full_name=full_name,
            email=email,
            country_id=country.id,
            department_id=department.id,
            job_title_id=job_title.id,
            salary=salary,
            currency="USD",
            employment_type=employment_type,
            hire_date=random_hire_date(),
            city=city,
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow(),
        )
        batch.append(employee)

        # Bulk insert when batch is full
        if len(batch) >= BATCH_SIZE:
            db.bulk_save_objects(batch)
            db.commit()
            total_inserted += len(batch)
            batch = []
            print(f"  Inserted {total_inserted}/{TOTAL_EMPLOYEES}...")

    # Insert remaining
    if batch:
        db.bulk_save_objects(batch)
        db.commit()
        total_inserted += len(batch)

    print(f"Done. {total_inserted} employees inserted.")


def main():
    start = datetime.utcnow()
    print("Starting seed...")

    first_names = load_names('first_names.txt')
    last_names = load_names('last_names.txt')
    print(f"Loaded {len(first_names)} first names, {len(last_names)} last names")

    db = SessionLocal()
    try:
        seed_base_data(db)
        seed_employees(db, first_names, last_names)
    finally:
        db.close()

    elapsed = (datetime.utcnow() - start).total_seconds()
    print(f"Seed completed in {elapsed:.2f} seconds")


if __name__ == '__main__':
    main()