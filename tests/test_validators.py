import pytest
from app.services.validators import validate_title, validate_protein, validate_servings, validate_recipe_data

@pytest.mark.smoke
def test_validate_title():
    result = validate_title("Valid Title")
    assert result == (True, "")

def test_empty_title():
    result = validate_title(" ")
    assert result == (False, "Title is required")

def test_long_title():
    long_title = "A" * 201
    result = validate_title(long_title)
    assert result == (False, "Title too long (max 200 characters)")

def test_one_character_title():
    result = validate_title("A")
    assert result == (True, "")

@pytest.mark.regression
def test_validate_protein():
    result = validate_protein(25)
    assert result == (True, "")

@pytest.mark.regression
def test_negative_protein():
    result = validate_protein(-5)
    assert result == (False, "Protein value unrealistically high")

def test_zero_protein():
    result = validate_protein(0)
    assert result == (False, "Protein is required")

def test_high_protein():
    result = validate_protein(501)
    assert result == (False, "Protein value unrealistically high")

@pytest.mark.regression
def test_validate_servings():
    result = validate_servings(2)
    assert result == (True, "")

@pytest.mark.regression
def test_zero_servings():
    result = validate_servings(0)
    assert result == (False, "Servings is required")

def test_negative_servings():
    result = validate_servings(-1)
    assert result == (False, "Servings cannot be negative")

@pytest.mark.regression
def test_validate_recipe_data():
    result = validate_recipe_data("Valid Title", 25, 2)
    assert result == (True, [])

def test_validate_recipe_data_with_errors():
    result = validate_recipe_data("", -5, 0)
    assert result == (False, ["Title is required", "Protein value unrealistically high", "Servings is required"])

