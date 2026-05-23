def test_create_country(client):
    response = client.post("/countries", json={
        "name": "United States",
        "code": "US"
    })
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "United States"
    assert data["code"] == "US"
    assert "id" in data


def test_create_duplicate_country(client):
    client.post("/countries", json={"name": "United States", "code": "US"})
    response = client.post("/countries", json={"name": "United States", "code": "US"})
    assert response.status_code == 400


def test_get_all_countries(client):
    client.post("/countries", json={"name": "United States", "code": "US"})
    client.post("/countries", json={"name": "India", "code": "IN"})
    response = client.get("/countries")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_country_by_id(client):
    created = client.post("/countries", json={"name": "United States", "code": "US"})
    country_id = created.json()["id"]
    response = client.get(f"/countries/{country_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "United States"


def test_get_nonexistent_country(client):
    response = client.get("/countries/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Country not found" 

def test_update_country(client):
    created = client.post("/countries", json={"name": "United States", "code": "US"})
    country_id = created.json()["id"]
    response = client.patch(f"/countries/{country_id}", json={"name": "USA"})
    assert response.status_code == 200
    assert response.json()["name"] == "USA"
    assert response.json()["code"] == "US"  # unchanged — testing partial update works

def test_delete_country(client):
    created = client.post("/countries", json={"name": "United States", "code": "US"})
    country_id = created.json()["id"]
    response = client.delete(f"/countries/{country_id}")
    assert response.status_code == 204