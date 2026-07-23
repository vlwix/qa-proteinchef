from fastapi.testclient import TestClient
from app.main import app
from app.database import SessionLocal
from app.models.recipe import Recipe

client = TestClient(app)

def test_seed_has_twelve_recipes():
    response = client.get("/recipes?limit=100")
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 12
    assert all(r["protein_g"]>15 for r in data)

def test_delete():
    response = client.post("/recipes", json={"title": "DB Test Recipe",
    "protein_g": 22.0,
    "calories": 250,
    "servings": 1,
    "prep_time_min": 5,
    "cook_time_min": 10,
    "id":55,
    "difficulty": "easy"})
    response = client.delete("/recipes/55")
    response = client.get("/recipes/55")
    assert response.status_code == 404

def test_duplicate_title():
    response = client.post("/recipes", json={"title": "Тест дубликат БД",
    "protein_g": 22.0,
    "calories": 250,
    "servings": 1,
    "prep_time_min": 5,
    "cook_time_min": 10,
    "difficulty": "easy"})
    response = client.post("/recipes", json={"title": "Тест дубликат БД",
    "protein_g": 22.0,
    "calories": 250,
    "servings": 1,
    "prep_time_min": 5,
    "cook_time_min": 10,
    "difficulty": "easy"})
    assert response.status_code == 400

def test_duplicate_recipe():
    original = client.get("/recipes/4").json()
    response = client.post("/recipes/4/duplicate")
    copy = response.json()
    assert len(copy["ingredients"]) == len(original["ingredients"])

def test_recipe_in_db():
    db = SessionLocal()
    count = db.query(Recipe).count()
    db.close()
    assert count >= 12

def test_tags_not_empty():
    response = client.get("/tags")
    assert response.status_code == 200
    assert len(response.json()) > 0

def test_create_tag():
    response = client.post("/tags", json={"name": "lab8-test-tag"})
    assert response.status_code == 201
    assert response.json()["name"] == "lab8-test-tag"

def test_create_duplicate_tag():
    client.post("/tags", json={"name": "lab8-duplicate-tag"})
    response = client.post("/tags", json={"name": "lab8-duplicate-tag"})
    assert response.status_code == 409