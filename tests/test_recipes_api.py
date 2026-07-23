from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

import pytest

@pytest.mark.smoke
def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"

@pytest.mark.smoke
def test_list_recipes_returns_200():
    response = client.get("/recipes")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

@pytest.mark.smoke
def test_get_recipe_by_id():
    response = client.get("/recipes")
    data = response.json()
    recipe_id = data[0]["id"]
    response = client.get(f"/recipes/{recipe_id}")
    assert response.status_code == 200
    recipe_data = response.json()
    assert recipe_data["id"] == recipe_id

@pytest.mark.regression
def test_create_recipe():
    response = client.post("/recipes", json={"title": "API Test Recipe",
    "protein_g": 22.0,
    "calories": 250,
    "servings": 1,
    "prep_time_min": 5,
    "cook_time_min": 10,
    "difficulty": "easy"})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "API Test Recipe"

@pytest.mark.regression
def test_create_recipe_missing_title():
    response = client.post("/recipes", json={"title": "",
    "protein_g": 22.0,
    "calories": 250,
    "servings": 1,
    "prep_time_min": 5,
    "cook_time_min": 10,
    "difficulty": "easy"})
    assert response.status_code == 422
    data = response.json()
    assert "detail" in data

RECIPE_PAYLOAD = {
    "protein_g": 22.0,
    "calories": 250,
    "servings": 1,
    "prep_time_min": 5,
    "cook_time_min": 10,
    "difficulty": "easy",
}

@pytest.mark.regression
def test_put_recipe():
    create_response = client.post("/recipes", json={"title": "API Test Recipe", **RECIPE_PAYLOAD})
    recipe_id = create_response.json()["id"]

    client.put(f"/recipes/{recipe_id}", json={"title": "Updated API Test Recipe", **RECIPE_PAYLOAD})

    get_response = client.get(f"/recipes/{recipe_id}")
    assert get_response.status_code == 200
    assert get_response.json()["title"] == "Updated API Test Recipe"
    
@pytest.mark.regression
def test_delete_recipe():
    create_response = client.post("/recipes", json={"title": "To Delete", **RECIPE_PAYLOAD})
    recipe_id = create_response.json()["id"]

    response = client.delete(f"/recipes/{recipe_id}")
    assert response.status_code == 204

    response = client.get(f"/recipes/{recipe_id}")
    assert response.status_code == 404

def test_get_q():
    response = client.get("/recipes/search?q=лосось")
    assert response.status_code == 200
    data = response.json()
    assert "лосось" in data[0]["title"].lower()

def test_get_min_protein():
    response = client.get("/recipes/search?min_protein=35")
    assert response.status_code == 200
    data = response.json()
    assert data[0]["protein_g"] >= 35

def test_get_max_time():
    response = client.get("/recipes/search?max_time=15")
    assert response.status_code == 200
    data = response.json()
    assert data[0]["cook_time_min"] <= 15

def test_stats_keys():
    response = client.get("/recipes/stats")
    assert response.status_code == 200
    data = response.json()
    assert "count" in data
    assert "avg_protein" in data
    assert "top_protein" in data

def test_stats_avg_protein():
    recipes = client.get("/recipes").json()
    expected_avg = round(sum(r["protein_g"] for r in recipes) / len(recipes), 2)

    stats = client.get("/recipes/stats").json()
    assert stats["avg_protein"] == expected_avg

def test_create_recipe_schema():
    # обязательные поля ответа: id, title, description, prep_time_min,
    # cook_time_min, servings, protein_g, calories, difficulty, is_published,
    # ingredients, tags
    response = client.post("/recipes", json={"title": "Schema Test", **RECIPE_PAYLOAD})
    data = response.json()
    assert "id" in data
    assert "title" in data
    assert "description" in data
    assert "prep_time_min" in data
    assert "cook_time_min" in data
    assert "servings" in data
    assert "protein_g" in data
    assert "calories" in data
    assert "difficulty" in data
    assert "is_published" in data
    assert "ingredients" in data
    assert "tags" in data