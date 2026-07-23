from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_recipe_full_lifecycle():
    response = client.post("/recipes", json={
        "title": "DB Test Recipe",
        "protein_g": 22.0,
        "calories": 250,
        "servings": 1,
        "prep_time_min": 5,
        "cook_time_min": 10,
        "difficulty": "easy",
    })
    assert response.status_code == 200
    recipe_id = response.json()["id"]

    response = client.get(f"/recipes/{recipe_id}")
    assert response.status_code == 200
    assert response.json()["id"] == recipe_id

    response = client.put(f"/recipes/{recipe_id}", json={
        "title": "DB Test Recipe Updated",
        "protein_g": 35.0,
        "calories": 250,
        "servings": 1,
        "prep_time_min": 5,
        "cook_time_min": 10,
        "difficulty": "easy",
    })
    assert response.status_code == 200
    assert response.json()["protein_g"] == 35.0

    response = client.get("/recipes/search?q=DB Test Recipe")
    assert response.status_code == 200
    assert len(response.json()) > 0

    response = client.delete(f"/recipes/{recipe_id}")
    assert response.status_code == 200

    response = client.get(f"/recipes/{recipe_id}")
    assert response.status_code == 404

def test_duplicate_flow():
    original = client.get("/recipes/4").json()
    original_ingredients_count = len(original["ingredients"])

    response = client.post("/recipes/4/duplicate")
    assert response.status_code == 201
    copy = response.json()

    assert "копия" in copy["title"]

    assert len(copy["ingredients"]) == original_ingredients_count


def test_stats_after_changes():
    count_before = client.get("/recipes/stats").json()["count"]

    response = client.post("/recipes", json={
        "title": "Stats Test Recipe",
        "protein_g": 22.0,
        "calories": 250,
        "servings": 1,
        "prep_time_min": 5,
        "cook_time_min": 10,
        "difficulty": "easy",
    })
    recipe_id = response.json()["id"]

    count_after_create = client.get("/recipes/stats").json()["count"]
    assert count_after_create == count_before + 1

    client.delete(f"/recipes/{recipe_id}")

    count_after_delete = client.get("/recipes/stats").json()["count"]
    assert count_after_delete == count_before


def test_search_pipeline():
    r1 = client.post("/recipes", json={
        "title": "High Protein Fast",
        "protein_g": 50.0,
        "calories": 300,
        "servings": 1,
        "prep_time_min": 5,
        "cook_time_min": 5,
        "difficulty": "easy",
    }).json()

    r2 = client.post("/recipes", json={
        "title": "Low Protein Slow",
        "protein_g": 10.0,
        "calories": 300,
        "servings": 1,
        "prep_time_min": 30,
        "cook_time_min": 30,
        "difficulty": "easy",
    }).json()

    result = client.get("/recipes/search?min_protein=30&max_time=20").json()
    titles = [r["title"] for r in result]
    assert "High Protein Fast" in titles
    assert "Low Protein Slow" not in titles

    client.delete(f"/recipes/{r1['id']}")
    client.delete(f"/recipes/{r2['id']}")


def test_tags_recipe():
    response = client.post("/tags", json={"name": "integration-lab"})
    assert response.status_code == 201
    tag_id = response.json()["id"]

    response = client.post("/recipes", json={
        "title": "DB Test Recipe with Tag",
        "protein_g": 22.0,
        "calories": 250,
        "servings": 1,
        "prep_time_min": 5,
        "cook_time_min": 10,
        "difficulty": "easy",
        "tag_ids": [tag_id],
    })
    assert response.status_code == 200
    recipe_id = response.json()["id"]

    response = client.get(f"/recipes/{recipe_id}")
    assert response.status_code == 200
    tag_ids_in_response = [t["id"] for t in response.json()["tags"]]
    assert tag_id in tag_ids_in_response