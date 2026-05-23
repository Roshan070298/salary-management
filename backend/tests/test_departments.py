def test_create_department(client):
    response = client.post("/departments", json={"name": "Engineering"})
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Engineering"
    assert "id" in data


def test_create_duplicate_department(client):
    client.post("/departments", json={"name": "Engineering"})
    response = client.post("/departments", json={"name": "Engineering"})
    assert response.status_code == 400


def test_get_all_departments(client):
    client.post("/departments", json={"name": "Engineering"})
    client.post("/departments", json={"name": "HR"})
    response = client.get("/departments")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_department_by_id(client):
    created = client.post("/departments", json={"name": "Engineering"})
    dept_id = created.json()["id"]
    response = client.get(f"/departments/{dept_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Engineering"


def test_get_nonexistent_department(client):
    response = client.get("/departments/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Department not found"

def test_update_department(client):
    created = client.post("/departments", json={"name": "Engineering"})
    dept_id = created.json()["id"]
    response = client.patch(f"/departments/{dept_id}", json={"name": "Tech"})
    assert response.status_code == 200
    assert response.json()["name"] == "Tech"

def test_delete_department(client):
    created = client.post("/departments", json={"name": "Engineering"})
    dept_id = created.json()["id"]
    response = client.delete(f"/departments/{dept_id}")
    assert response.status_code == 204