import uuid
import time

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_list_recipes_returns_200(client):
    response = client.get("/recipes")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_recipe_by_id(client):
    data = client.get("/recipes").json()
    recipe_id = data[0]["id"]
    response = client.get(f"/recipes/{recipe_id}")
    assert response.status_code == 200
    assert response.json()["id"] == recipe_id

def sample_recipe_payload():
    return {
        "title": f"Test Recipe {uuid.uuid4()}",
        "protein_g": 22.0,
        "calories": 250,
        "servings": 1,
        "prep_time_min": 5,
        "cook_time_min": 10,
        "difficulty": "easy"
    }

def test_create_recipe(client):
    payload = sample_recipe_payload()
    response = client.post("/recipes", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["protein_g"] == payload["protein_g"]
    assert data["calories"] == payload["calories"]
    assert data["servings"] == payload["servings"]
    assert data["prep_time_min"] == payload["prep_time_min"]
    assert data["cook_time_min"] == payload["cook_time_min"]
    assert data["difficulty"] == payload["difficulty"]

