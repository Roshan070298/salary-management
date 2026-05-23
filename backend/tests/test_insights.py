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