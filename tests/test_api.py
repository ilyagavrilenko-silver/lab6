
from fastapi.testclient import TestClient
from app.main import app, materials


client = TestClient(app)


def setup_function():
    materials.clear()
    materials[1] = {
        "id": 1,
        "name": "Test material",
        "category": "Test",
        "unit": "pcs",
        "quantity": 10,
        "location": "A1",
    }


def test_get_materials():
    response = client.get("/api/v1/materials/")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_material_by_id():
    response = client.get("/api/v1/materials/1")
    assert response.status_code == 200
    assert response.json()["name"] == "Test material"


def test_get_missing_material():
    response = client.get("/api/v1/materials/999")
    assert response.status_code == 404


def test_create_material():
    payload = {
        "name": "Bolt",
        "category": "Fasteners",
        "unit": "pcs",
        "quantity": 5,
        "location": "B2",
    }
    response = client.post("/api/v1/materials/", json=payload)
    assert response.status_code == 201
    assert response.json()["name"] == "Bolt"


def test_create_material_with_negative_quantity():
    payload = {
        "name": "Bad",
        "category": "Test",
        "unit": "pcs",
        "quantity": -2,
        "location": "B2",
    }
    response = client.post("/api/v1/materials/", json=payload)
    assert response.status_code == 400


def test_delete_material():
    response = client.delete("/api/v1/materials/1")
    assert response.status_code == 200
    assert client.get("/api/v1/materials/1").status_code == 404


def test_delete_missing_material():
    response = client.delete("/api/v1/materials/404")
    assert response.status_code == 404


def test_create_material_rejects_whitespace_only_name():
    payload = {
        "name": "   ",
        "category": "Test",
        "unit": "pcs",
        "quantity": 5,
        "location": "B2",
    }
    response = client.post("/api/v1/materials/", json=payload)
    assert response.status_code == 400


def test_create_material_trims_text_fields():
    payload = {
        "name": "  Bolt  ",
        "category": " Fasteners ",
        "unit": " pcs ",
        "quantity": 5,
        "location": " B2 ",
    }
    response = client.post("/api/v1/materials/", json=payload)

    assert response.status_code == 201
    assert response.json()["name"] == "Bolt"
    assert response.json()["category"] == "Fasteners"
    assert response.json()["unit"] == "pcs"
    assert response.json()["location"] == "B2"
