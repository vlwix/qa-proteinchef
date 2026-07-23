"""External nutrition API stub (used in mock lab)."""

import httpx


def fetch_protein_from_external_api(food_name: str) -> float:
    """Fetch protein content from external API.

    In production this would call a real API. Used for mocking exercises.
    """
    response = httpx.get(
        "https://api.example.com/nutrition",
        params={"food": food_name},
        timeout=5.0,
    )
    response.raise_for_status()
    data = response.json()
    return float(data.get("protein_g", 0))


def enrich_recipe_with_external_data(recipe_title: str, base_protein: float) -> float:
    """Combine local and external protein data."""
    try:
        external = fetch_protein_from_external_api(recipe_title)
        return round((base_protein + external) / 2, 2)
    except Exception:
        return base_protein
