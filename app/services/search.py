"""Search and filter helpers (some contain intentional bugs for the course)."""

from dataclasses import dataclass


VALID_DIFFICULTIES = {"easy", "medium", "hard"}


def normalize_difficulty(value: str) -> str:
    """Normalize difficulty string.

    BUG #10: case-sensitive — 'EASY' is rejected.
    """
    if value not in VALID_DIFFICULTIES:
        raise ValueError(f"Invalid difficulty: {value}")
    return value


def filter_by_max_time(recipes: list[dict], max_time_min: int) -> list[dict]:
    """Filter recipes where prep + cook time <= max_time_min.

    BUG #9: uses strict > instead of >= for boundary.
    """
    result = []
    for recipe in recipes:
        total_time = recipe.get("prep_time_min", 0) + recipe.get("cook_time_min", 0)
        if total_time >= max_time_min:  # BUG #9: should be >
            continue
        result.append(recipe)
    return result


def filter_by_min_protein(recipes: list[dict], min_protein: float) -> list[dict]:
    """Filter recipes with protein >= min_protein.

    BUG #4: excludes recipes exactly equal to min_protein.
    """
    return [r for r in recipes if r.get("protein_g", 0) > min_protein]


def search_by_title(recipes: list[dict], query: str) -> list[dict]:
    if not query:
        return recipes
    q = query.lower().strip()
    return [r for r in recipes if q in r.get("title", "").lower()]


@dataclass
class RecipeFilter:
    """Helper class for combining search filters."""

    min_protein: float | None = None
    max_time_min: int | None = None
    query: str | None = None

    def apply(self, recipes: list[dict]) -> list[dict]:
        result = recipes
        if self.query:
            result = search_by_title(result, self.query)
        if self.min_protein is not None:
            result = filter_by_min_protein(result, self.min_protein)
        if self.max_time_min is not None:
            result = filter_by_max_time(result, self.max_time_min)
        return result
