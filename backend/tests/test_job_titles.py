def test_create_job_title(client):
    response = client.post("/job-titles", json={"name": "Software Engineer"})
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Software Engineer"
    assert "id" in data


def test_create_duplicate_job_title(client):
    client.post("/job-titles", json={"name": "Software Engineer"})
    response = client.post("/job-titles", json={"name": "Software Engineer"})
    assert response.status_code == 400


def test_get_all_job_titles(client):
    client.post("/job-titles", json={"name": "Software Engineer"})
    client.post("/job-titles", json={"name": "Product Manager"})
    response = client.get("/job-titles")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_job_title_by_id(client):
    created = client.post("/job-titles", json={"name": "Software Engineer"})
    job_title_id = created.json()["id"]
    response = client.get(f"/job-titles/{job_title_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Software Engineer"


def test_get_nonexistent_job_title(client):
    response = client.get("/job-titles/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Job title not found"

def test_update_job_title(client):
    created = client.post("/job-titles", json={"name": "Software Engineer"})
    job_title_id = created.json()["id"]
    response = client.patch(f"/job-titles/{job_title_id}", json={"name": "Senior Software Engineer"})
    assert response.status_code == 200
    assert response.json()["name"] == "Senior Software Engineer"

def test_delete_job_title(client):
    created = client.post("/job-titles", json={"name": "Software Engineer"})
    job_title_id = created.json()["id"]
    response = client.delete(f"/job-titles/{job_title_id}")
    assert response.status_code == 204