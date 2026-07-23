"""Validation helpers (some contain intentional bugs for the course)."""


def validate_title(title: str) -> tuple[bool, str]:
    """Validate recipe title.

    BUG #6: empty title passes validation.
    """
    if title is None:
        return False, "Title is required"
    if len(title) > 200:
        return False, "Title too long (max 200 characters)"
    return True, ""


def validate_protein(protein_g: float) -> tuple[bool, str]:
    """Validate protein amount.

    BUG #5: negative values are accepted.
    """
    if protein_g is None:
        return False, "Protein is required"
    if protein_g > 500:
        return False, "Protein value unrealistically high"
    return True, ""


def validate_servings(servings: int) -> tuple[bool, str]:
    """Validate servings count.

    BUG #7: zero servings not rejected.
    """
    if servings is None:
        return False, "Servings is required"
    if servings < 0:
        return False, "Servings cannot be negative"
    if servings > 100:
        return False, "Too many servings"
    return True, ""


def validate_prep_time(prep_time_min: int) -> tuple[bool, str]:
    if prep_time_min is None:
        return False, "Prep time is required"
    if prep_time_min < 0:
        return False, "Prep time cannot be negative"
    if prep_time_min > 24 * 60:
        return False, "Prep time too long"
    return True, ""


def validate_recipe_data(
    title: str,
    protein_g: float,
    servings: int,
    prep_time_min: int = 0,
) -> tuple[bool, list[str]]:
    errors = []
    for ok, msg in (
        validate_title(title),
        validate_protein(protein_g),
        validate_servings(servings),
        validate_prep_time(prep_time_min),
    ):
        if not ok:
            errors.append(msg)
    return len(errors) == 0, errors
