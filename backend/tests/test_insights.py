def create_test_data(client):
    """Helper to set up employees for insight assertions."""
    country = client.post("/countries", json={"name": "United States", "code": "US"}).json()
    department = client.post("/departments", json={"name": "Engineering"}).json()
    job_title = client.post("/job-titles", json={"name": "Software Engineer"}).json()

    salaries = [60000, 80000, 100000]
    for i, salary in enumerate(salaries):
        client.post("/employees", json={
            "first_name": f"Employee{i}",
            "last_name": "Test",
            "email": f"emp{i}@example.com",
            "country_id": country["id"],
            "department_id": department["id"],
            "job_title_id": job_title["id"],
            "salary": salary,
            "currency": "USD",
            "employment_type": "Full-time",
            "hire_date": "2021-01-15T00:00:00",
            "city": "New York"
        })
    return country["id"], job_title["id"]


def test_salary_stats_by_country(client):
    country_id, _ = create_test_data(client)
    response = client.get(f"/insights/country/{country_id}/salary-stats")
    assert response.status_code == 200
    data = response.json()
    assert data["min_salary"] == 60000
    assert data["max_salary"] == 100000
    assert data["avg_salary"] == 80000


def test_avg_salary_by_job_title_and_country(client):
    country_id, job_title_id = create_test_data(client)
    response = client.get(f"/insights/country/{country_id}/job-title/{job_title_id}/avg-salary")
    assert response.status_code == 200
    data = response.json()
    assert data["avg_salary"] == 80000


def test_headcount_by_country(client):
    country_id, _ = create_test_data(client)
    response = client.get("/insights/headcount-by-country")
    assert response.status_code == 200
    data = response.json()
    assert data[0]["headcount"] == 3


def test_salary_stats_by_department(client):
    create_test_data(client)
    response = client.get("/insights/department-salary-stats")
    assert response.status_code == 200
    data = response.json()
    assert data[0]["department"] == "Engineering"
    assert data[0]["avg_salary"] == 80000
    
def test_salary_stats_by_country_no_employees(client):
    """Country exists but has no employees."""
    country = client.post("/countries", json={"name": "Canada", "code": "CA"}).json()
    response = client.get(f"/insights/country/{country['id']}/salary-stats")
    assert response.status_code == 200
    data = response.json()
    assert data["min_salary"] is None
    assert data["max_salary"] is None
    assert data["avg_salary"] is None
    assert data["headcount"] == 0


def test_salary_stats_nonexistent_country(client):
    """Country doesn't exist at all."""
    response = client.get("/insights/country/999/salary-stats")
    assert response.status_code == 404


def test_avg_salary_no_employees_for_job_title(client):
    """Job title exists in country but has no employees."""
    country = client.post("/countries", json={"name": "Canada", "code": "CA"}).json()
    job_title = client.post("/job-titles", json={"name": "Designer"}).json()
    response = client.get(f"/insights/country/{country['id']}/job-title/{job_title['id']}/avg-salary")
    assert response.status_code == 200
    assert response.json()["avg_salary"] == 0


def test_headcount_by_country_no_employees(client):
    """No employees in DB at all."""
    response = client.get("/insights/headcount-by-country")
    assert response.status_code == 200
    assert response.json() == []


def test_headcount_by_country_multiple_countries(client):
    """Headcount is correct across multiple countries."""
    create_test_data(client)  # 3 employees in US
    # Add 1 employee in India
    india = client.post("/countries", json={"name": "India", "code": "IN"}).json()
    dept = client.post("/departments", json={"name": "HR"}).json()
    jt = client.post("/job-titles", json={"name": "HR Manager"}).json()
    client.post("/employees", json={
        "first_name": "Raj",
        "last_name": "Kumar",
        "email": "raj@example.com",
        "country_id": india["id"],
        "department_id": dept["id"],
        "job_title_id": jt["id"],
        "salary": 50000,
        "currency": "USD",
        "employment_type": "Full-time",
        "hire_date": "2021-01-15T00:00:00",
        "city": "Mumbai"
    })
    response = client.get("/insights/headcount-by-country")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["headcount"] == 3  # US first — ordered by headcount desc
    assert data[1]["headcount"] == 1  # India second


def test_department_salary_stats_no_employees(client):
    """No employees in DB."""
    response = client.get("/insights/department-salary-stats")
    assert response.status_code == 200
    assert response.json() == []


def test_top_earners(client):
    """Top earners returns max 10 and in correct order."""
    create_test_data(client)
    response = client.get("/insights/top-earners")
    assert response.status_code == 200
    data = response.json()
    assert len(data) <= 10
    assert data[0]["salary"] >= data[-1]["salary"]  # descending order