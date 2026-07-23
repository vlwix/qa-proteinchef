from app.services.search import RecipeFilter, search_by_title, filter_by_min_protein, filter_by_max_time, normalize_difficulty     
import pytest
from app.services.validators import validate_protein


@pytest.fixture
def recipes():
    return [
        {"title": "Easy Chicken", "protein_g": 25, "prep_time_min": 10, "cook_time_min": 20},
        {"title": "Medium Beef", "protein_g": 30, "prep_time_min": 15, "cook_time_min": 30},
        {"title": "Hard Fish", "protein_g": 15, "prep_time_min": 20, "cook_time_min": 40},
    ]
def test_search_by_title(recipes):
    result = search_by_title(recipes, "chicken")
    assert len(result) == 1
    assert result[0]["title"] == "Easy Chicken"

def test_min_protein_filter(recipes):
    result = filter_by_min_protein(recipes, 30)
    assert len(result) == 1
    for r in result:
        assert r["protein_g"] >= 30

def test_combined_query_and_max_time(recipes):
    f = RecipeFilter(query="chicken", max_time_min=60)
    result = f.apply(recipes)
    assert len(result) == 1
    assert result[0]["title"] == "Easy Chicken"

def test_normalize_difficulty():
    assert normalize_difficulty("easy") == "easy"
    with pytest.raises(ValueError):
        normalize_difficulty("EASY")

@pytest.mark.parametrize("max_time,expected_count", [
    (15, 1),
    (30, 2),
    (60, 3),
    (20, 2),
    (40, 3)
])
def test_filter_by_max_time(recipes, max_time, expected_count):
    result = filter_by_max_time(recipes, max_time)
    assert len(result) == expected_count

@pytest.mark.parametrize("protein_g,expected_ok", [
    (25, True),    # нормальное значение
    (0, True),     # ноль проходит
    (-5, True),    # баг #5 — отрицательный тоже проходит
    (501, False),  # выше максимума
    (500, True),   # граница — ровно 500 проходит
])
def test_validate_protein(protein_g, expected_ok):
    ok, _ = validate_protein(protein_g)
    assert ok == expected_ok