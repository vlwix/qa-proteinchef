import time

def test_list_recipes_response_time(client):
    start = time.perf_counter()
    response = client.get("/recipes?limit=100")
    elapsed = time.perf_counter() - start
    assert response.status_code == 200
    assert elapsed < 2.0

def test_search_response_time(client):
    start = time.perf_counter()
    response = client.get("/recipes/search?q=курица")
    elapsed = time.perf_counter() - start
    assert response.status_code == 200
    assert elapsed < 2.0

def test_large_title_rejected(client):
    response = client.post("/recipes", json={
        "title": "A" * 5000,
        "protein_g": 22.0,
        "calories": 250,
        "servings": 1,
        "prep_time_min": 5,
        "cook_time_min": 10,
        "difficulty": "easy",
    })
    assert response.status_code == 422

def test_special_characters_in_title(client):
    titles = [
        "<script>alert(1)</script>",
        "🥗 Салат с эмодзи",
        "'; DROP TABLE recipes;--",
    ]
    for title in titles:
        response = client.post("/recipes", json={
            "title": title,
            "protein_g": 22.0,
            "calories": 250,
            "servings": 1,
            "prep_time_min": 5,
            "cook_time_min": 10,
            "difficulty": "easy",
        })
        assert response.status_code == 200
        recipe_id = response.json()["id"]

        get_response = client.get(f"/recipes/{recipe_id}")
        assert get_response.status_code == 200
        assert get_response.json()["title"] == title



