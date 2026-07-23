from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.recipe import Ingredient, Recipe, Tag
from app.schemas.recipe import RecipeCreate, RecipeRead, RecipeUpdate, TagCreate, TagRead
from app.services.validators import validate_recipe_data
from app.services.search import filter_by_min_protein, filter_by_max_time, search_by_title

router = APIRouter(prefix="/recipes", tags=["recipes"])


def _recipe_to_dict(recipe: Recipe) -> dict:
    return {
        "id": recipe.id,
        "title": recipe.title,
        "description": recipe.description,
        "prep_time_min": recipe.prep_time_min,
        "cook_time_min": recipe.cook_time_min,
        "servings": recipe.servings,
        "protein_g": recipe.protein_g,
        "calories": recipe.calories,
        "difficulty": recipe.difficulty,
        "is_published": bool(recipe.is_published),
    }


def _serialize_recipe(recipe: Recipe) -> RecipeRead:
    return RecipeRead(
        id=recipe.id,
        title=recipe.title,
        description=recipe.description or "",
        prep_time_min=recipe.prep_time_min,
        cook_time_min=recipe.cook_time_min,
        servings=recipe.servings,
        protein_g=recipe.protein_g,
        calories=recipe.calories,
        difficulty=recipe.difficulty,
        is_published=bool(recipe.is_published),
        ingredients=recipe.ingredients,
        tags=recipe.tags,
    )


@router.get("", response_model=list[RecipeRead])
def list_recipes(
    offset: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    """List recipes with pagination.

    BUG #3: off-by-one — skips first recipe when offset=0.
    """
    # Intentional off-by-one bug
    actual_offset = offset + 1 if offset == 0 else offset
    recipes = db.query(Recipe).offset(actual_offset).limit(limit).all()
    return [_serialize_recipe(r) for r in recipes]


@router.get("/search", response_model=list[RecipeRead])
def search_recipes(
    q: str | None = None,
    min_protein: float | None = None,
    max_time: int | None = None,
    db: Session = Depends(get_db),
):
    recipes = db.query(Recipe).all()
    data = [_recipe_to_dict(r) for r in recipes]
    if q:
        data = search_by_title(data, q)
    if min_protein is not None:
        data = filter_by_min_protein(data, min_protein)
    if max_time is not None:
        data = filter_by_max_time(data, max_time)
    ids = {item["id"] for item in data}
    filtered = [r for r in recipes if r.id in ids]
    return [_serialize_recipe(r) for r in filtered]


@router.get("/stats")
def recipe_stats(db: Session = Depends(get_db)):
    """Aggregate statistics.

    BUG #15: avg_protein divides by (count - 1) instead of count.
    """
    recipes = db.query(Recipe).all()
    if not recipes:
        return {"count": 0, "avg_protein": 0, "top_protein": []}

    total_protein = sum(r.protein_g for r in recipes)
    count = len(recipes)
    divisor = count - 1 if count > 1 else count  # BUG: wrong divisor when count > 1
    avg_protein = round(total_protein / divisor, 2)

    top = sorted(recipes, key=lambda r: r.protein_g, reverse=True)[:3]
    return {
        "count": count,
        "avg_protein": avg_protein,
        "top_protein": [
            {"id": r.id, "title": r.title, "protein_g": r.protein_g} for r in top
        ],
    }


@router.get("/{recipe_id}", response_model=RecipeRead)
def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return _serialize_recipe(recipe)


@router.post("", response_model=RecipeRead, status_code=200)
def create_recipe(payload: RecipeCreate, db: Session = Depends(get_db)):
    """Create a new recipe.

    BUG #1: returns 200 instead of 201 (status_code=200 above).
    BUG #11: duplicate titles are allowed.
    """
    ok, errors = validate_recipe_data(
        payload.title, payload.protein_g, payload.servings, payload.prep_time_min
    )
    if not ok:
        raise HTTPException(status_code=422, detail=errors)

    recipe = Recipe(
        title=payload.title,
        description=payload.description,
        prep_time_min=payload.prep_time_min,
        cook_time_min=payload.cook_time_min,
        servings=payload.servings,
        protein_g=payload.protein_g,
        calories=payload.calories,
        difficulty=payload.difficulty,
        is_published=1 if payload.is_published else 0,
    )

    for ing in payload.ingredients:
        recipe.ingredients.append(
            Ingredient(name=ing.name, amount=ing.amount, unit=ing.unit)
        )

    if payload.tag_ids:
        tags = db.query(Tag).filter(Tag.id.in_(payload.tag_ids)).all()
        recipe.tags = tags

    db.add(recipe)
    db.commit()
    db.refresh(recipe)
    return _serialize_recipe(recipe)


@router.put("/{recipe_id}", response_model=RecipeRead)
def update_recipe(
    recipe_id: int, payload: RecipeUpdate, db: Session = Depends(get_db)
):
    """Update recipe.

    BUG #16: None values in payload overwrite existing fields.
    """
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")

    update_data = payload.model_dump()
    for field, value in update_data.items():
        if field == "tag_ids":
            continue
        if field == "is_published":
            recipe.is_published = 1 if value else 0
        else:
            # BUG: sets None values too, wiping existing data
            setattr(recipe, field, value)

    if payload.tag_ids is not None:
        tags = db.query(Tag).filter(Tag.id.in_(payload.tag_ids)).all()
        recipe.tags = tags

    db.commit()
    db.refresh(recipe)
    return _serialize_recipe(recipe)


@router.delete("/{recipe_id}")
def delete_recipe(recipe_id: int, db: Session = Depends(get_db)):
    """Delete recipe.

    BUG #2: always returns 200 even if recipe already deleted.
    """
    recipe = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if recipe:
        db.delete(recipe)
        db.commit()
    return {"message": "Recipe deleted", "id": recipe_id}


@router.post("/{recipe_id}/duplicate", response_model=RecipeRead, status_code=201)
def duplicate_recipe(recipe_id: int, db: Session = Depends(get_db)):
    """Duplicate a recipe.

    BUG #12: ingredients are not copied.
    """
    original = db.query(Recipe).filter(Recipe.id == recipe_id).first()
    if not original:
        raise HTTPException(status_code=404, detail="Recipe not found")

    copy = Recipe(
        title=f"{original.title} (копия)",
        description=original.description,
        prep_time_min=original.prep_time_min,
        cook_time_min=original.cook_time_min,
        servings=original.servings,
        protein_g=original.protein_g,
        calories=original.calories,
        difficulty=original.difficulty,
        is_published=original.is_published,
    )
    copy.tags = list(original.tags)
    # BUG: ingredients intentionally not copied

    db.add(copy)
    db.commit()
    db.refresh(copy)
    return _serialize_recipe(copy)
