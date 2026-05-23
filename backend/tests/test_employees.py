import pytest


# ── Helpers ───────────────────────────────────────────────────────────────────

def create_dependencies(client):
    """Helper to create country, department, job title needed for employee."""
    country = client.post("/countries", json={"name": "United States", "code": "US"}).json()
    department = client.post("/departments", json={"name": "Engineering"}).json()
    job_title = client.post("/job-titles", json={"name": "Software Engineer"}).json()
    return country["id"], department["id"], job_title["id"]


def employee_payload(country_id, department_id, job_title_id):
    return {
        "first_name": "John",
        "last_name": "Doe",
        "email": "john.doe@example.com",
        "country_id": country_id,
        "department_id": department_id,
        "job_title_id": job_title_id,
        "salary": 90000.0,
        "currency": "USD",
        "employment_type": "Full-time",
        "hire_date": "2021-01-15T00:00:00",
        "city": "New York"
    }


# ── Tests ─────────────────────────────────────────────────────────────────────

def test_create_employee(client):
    country_id, department_id, job_title_id = create_dependencies(client)
    response = client.post("/employees", json=employee_payload(country_id, department_id, job_title_id))
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "john.doe@example.com"
    assert data["full_name"] == "John Doe"
    assert "id" in data


def test_create_duplicate_email(client):
    country_id, department_id, job_title_id = create_dependencies(client)
    payload = employee_payload(country_id, department_id, job_title_id)
    client.post("/employees", json=payload)
    response = client.post("/employees", json=payload)
    assert response.status_code == 400


def test_get_all_employees(client):
    country_id, department_id, job_title_id = create_dependencies(client)
    payload = employee_payload(country_id, department_id, job_title_id)
    client.post("/employees", json=payload)
    response = client.get("/employees")
    assert response.status_code == 200
    assert len(response.json()["items"]) == 1


def test_get_employee_by_id(client):
    country_id, department_id, job_title_id = create_dependencies(client)
    created = client.post("/employees", json=employee_payload(country_id, department_id, job_title_id))
    emp_id = created.json()["id"]
    response = client.get(f"/employees/{emp_id}")
    assert response.status_code == 200
    assert response.json()["email"] == "john.doe@example.com"


def test_get_nonexistent_employee(client):
    response = client.get("/employees/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Employee not found"


def test_update_employee(client):
    country_id, department_id, job_title_id = create_dependencies(client)
    created = client.post("/employees", json=employee_payload(country_id, department_id, job_title_id))
    emp_id = created.json()["id"]
    response = client.patch(f"/employees/{emp_id}", json={"salary": 120000.0})  # patch not put
    assert response.status_code == 200
    assert response.json()["salary"] == 120000.0


def test_delete_employee(client):
    country_id, department_id, job_title_id = create_dependencies(client)
    created = client.post("/employees", json=employee_payload(country_id, department_id, job_title_id))
    emp_id = created.json()["id"]
    response = client.delete(f"/employees/{emp_id}")
    assert response.status_code == 204


def test_get_employees_pagination(client):
    country_id, department_id, job_title_id = create_dependencies(client)
    for i in range(5):
        payload = employee_payload(country_id, department_id, job_title_id)
        payload["email"] = f"employee{i}@example.com"
        client.post("/employees", json=payload)
    response = client.get("/employees?page=1&page_size=3")
    assert response.status_code == 200
    data = response.json()
    assert len(data["items"]) == 3
    assert data["total"] == 5


def test_search_employees_by_name(client):
    country_id, department_id, job_title_id = create_dependencies(client)
    client.post("/employees", json=employee_payload(country_id, department_id, job_title_id))
    response = client.get("/employees?search=John")
    assert response.status_code == 200
    assert len(response.json()["items"]) == 1