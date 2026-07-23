"""Nutrition calculation helpers (some contain intentional bugs for the course)."""


def calculate_protein_per_serving(total_protein_g: float, servings: int) -> float:
    """Return protein grams per one serving."""
    if servings <= 0:
        return 0.0
    return round(total_protein_g / servings, 2)


def calculate_total_protein(protein_per_serving: float, servings: int) -> float:
    """Return total protein for all servings.

    BUG #8: divides instead of multiplying.
    """
    if servings <= 0:
        return 0.0
    return round(protein_per_serving / servings, 2)


def calculate_calories_per_serving(total_calories: int, servings: int) -> int:
    if servings <= 0:
        return 0
    return total_calories // servings


def is_high_protein(protein_g: float, threshold: float = 20.0) -> bool:
    return protein_g >= threshold
