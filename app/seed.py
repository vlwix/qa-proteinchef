"""Seed database with high-protein recipes."""

from sqlalchemy.orm import Session

from app.models.recipe import Ingredient, Recipe, Tag


SEED_RECIPES = [
    {
        "title": "Омлет с сыром и шпинатом",
        "description": "Быстрый белковый завтрак на сковороде.",
        "prep_time_min": 5,
        "cook_time_min": 10,
        "servings": 1,
        "protein_g": 25.0,
        "calories": 320,
        "difficulty": "easy",
        "ingredients": [
            {"name": "Яйца", "amount": 3, "unit": "шт"},
            {"name": "Сыр твёрдый", "amount": 40, "unit": "g"},
            {"name": "Шпинат", "amount": 50, "unit": "g"},
        ],
        "tags": ["high-protein", "quick", "breakfast"],
    },
    {
        "title": "Куриная грудка на гриле",
        "description": "Классика фитнес-меню — сочная грудка с специями.",
        "prep_time_min": 10,
        "cook_time_min": 25,
        "servings": 2,
        "protein_g": 40.0,
        "calories": 280,
        "difficulty": "easy",
        "ingredients": [
            {"name": "Куриная грудка", "amount": 300, "unit": "g"},
            {"name": "Оливковое масло", "amount": 10, "unit": "ml"},
            {"name": "Паприка", "amount": 5, "unit": "g"},
        ],
        "tags": ["high-protein", "meal-prep", "dinner"],
    },
    {
        "title": "Творожная запеканка",
        "description": "Нежная запеканка без муки — много белка, мало сахара.",
        "prep_time_min": 15,
        "cook_time_min": 40,
        "servings": 4,
        "protein_g": 30.0,
        "calories": 220,
        "difficulty": "medium",
        "ingredients": [
            {"name": "Творог 5%", "amount": 500, "unit": "g"},
            {"name": "Яйца", "amount": 2, "unit": "шт"},
            {"name": "Манка", "amount": 30, "unit": "g"},
        ],
        "tags": ["high-protein", "breakfast", "meal-prep"],
    },
    {
        "title": "Лосось запечённый с лимоном",
        "description": "Омега-3 и белок в одном блюде.",
        "prep_time_min": 10,
        "cook_time_min": 20,
        "servings": 2,
        "protein_g": 35.0,
        "calories": 350,
        "difficulty": "medium",
        "ingredients": [
            {"name": "Филе лосося", "amount": 250, "unit": "g"},
            {"name": "Лимон", "amount": 1, "unit": "шт"},
            {"name": "Укроп", "amount": 10, "unit": "g"},
        ],
        "tags": ["high-protein", "dinner", "quick"],
    },
    {
        "title": "Протеиновые панкейки",
        "description": "Пышные панкейки на овсяной муке и протеине.",
        "prep_time_min": 10,
        "cook_time_min": 15,
        "servings": 2,
        "protein_g": 20.0,
        "calories": 290,
        "difficulty": "easy",
        "ingredients": [
            {"name": "Овсяная мука", "amount": 60, "unit": "g"},
            {"name": "Сывороточный протеин", "amount": 30, "unit": "g"},
            {"name": "Яйца", "amount": 2, "unit": "шт"},
        ],
        "tags": ["high-protein", "breakfast", "quick"],
    },
    {
        "title": "Греческий йогурт с орехами",
        "description": "Перекус за 3 минуты — белок и полезные жиры.",
        "prep_time_min": 3,
        "cook_time_min": 0,
        "servings": 1,
        "protein_g": 18.0,
        "calories": 250,
        "difficulty": "easy",
        "ingredients": [
            {"name": "Греческий йогурт 2%", "amount": 200, "unit": "g"},
            {"name": "Грецкие орехи", "amount": 30, "unit": "g"},
            {"name": "Мёд", "amount": 10, "unit": "g"},
        ],
        "tags": ["high-protein", "quick", "snack"],
    },
    {
        "title": "Говяжий стейк medium-rare",
        "description": "Сочный стейк — максимум белка на порцию.",
        "prep_time_min": 5,
        "cook_time_min": 12,
        "servings": 1,
        "protein_g": 42.0,
        "calories": 400,
        "difficulty": "hard",
        "ingredients": [
            {"name": "Говядина рибай", "amount": 250, "unit": "g"},
            {"name": "Сливочное масло", "amount": 15, "unit": "g"},
            {"name": "Чеснок", "amount": 2, "unit": "шт"},
        ],
        "tags": ["high-protein", "dinner"],
    },
    {
        "title": "Тунец с авокадо",
        "description": "Салат без готовки — идеален после тренировки.",
        "prep_time_min": 10,
        "cook_time_min": 0,
        "servings": 1,
        "protein_g": 32.0,
        "calories": 310,
        "difficulty": "easy",
        "ingredients": [
            {"name": "Тунец в собственном соку", "amount": 150, "unit": "g"},
            {"name": "Авокадо", "amount": 1, "unit": "шт"},
            {"name": "Лимонный сок", "amount": 15, "unit": "ml"},
        ],
        "tags": ["high-protein", "quick", "snack"],
    },
    {
        "title": "Творожные сырники",
        "description": "Хрустящие сырники на сковороде.",
        "prep_time_min": 15,
        "cook_time_min": 20,
        "servings": 3,
        "protein_g": 22.0,
        "calories": 260,
        "difficulty": "medium",
        "ingredients": [
            {"name": "Творог 9%", "amount": 400, "unit": "g"},
            {"name": "Яйцо", "amount": 1, "unit": "шт"},
            {"name": "Рисовая мука", "amount": 40, "unit": "g"},
        ],
        "tags": ["high-protein", "breakfast"],
    },
    {
        "title": "Котлеты из индейки",
        "description": "Диетические котлеты — можно заморозить на неделю.",
        "prep_time_min": 20,
        "cook_time_min": 25,
        "servings": 4,
        "protein_g": 28.0,
        "calories": 240,
        "difficulty": "medium",
        "ingredients": [
            {"name": "Фарш индейки", "amount": 500, "unit": "g"},
            {"name": "Лук", "amount": 1, "unit": "шт"},
            {"name": "Яйцо", "amount": 1, "unit": "шт"},
        ],
        "tags": ["high-protein", "meal-prep", "dinner"],
    },
    {
        "title": "Яичница с беконом",
        "description": "Кето-завтрак с высоким содержанием белка.",
        "prep_time_min": 5,
        "cook_time_min": 10,
        "servings": 1,
        "protein_g": 24.0,
        "calories": 380,
        "difficulty": "easy",
        "ingredients": [
            {"name": "Яйца", "amount": 3, "unit": "шт"},
            {"name": "Бекон", "amount": 80, "unit": "g"},
        ],
        "tags": ["high-protein", "breakfast", "quick"],
    },
    {
        "title": "Протеиновый смузи",
        "description": "Напиток после тренировки — быстро и удобно.",
        "prep_time_min": 5,
        "cook_time_min": 0,
        "servings": 1,
        "protein_g": 30.0,
        "calories": 200,
        "difficulty": "easy",
        "ingredients": [
            {"name": "Сывороточный протеин", "amount": 30, "unit": "g"},
            {"name": "Банан", "amount": 1, "unit": "шт"},
            {"name": "Молоко 1.5%", "amount": 250, "unit": "ml"},
        ],
        "tags": ["high-protein", "quick", "snack"],
    },
]


def seed_database(db: Session) -> None:
    if db.query(Recipe).count() > 0:
        return

    tag_cache: dict[str, Tag] = {}
    for recipe_data in SEED_RECIPES:
        tag_objects = []
        for tag_name in recipe_data["tags"]:
            if tag_name not in tag_cache:
                tag = Tag(name=tag_name)
                db.add(tag)
                db.flush()
                tag_cache[tag_name] = tag
            tag_objects.append(tag_cache[tag_name])

        recipe = Recipe(
            title=recipe_data["title"],
            description=recipe_data["description"],
            prep_time_min=recipe_data["prep_time_min"],
            cook_time_min=recipe_data["cook_time_min"],
            servings=recipe_data["servings"],
            protein_g=recipe_data["protein_g"],
            calories=recipe_data["calories"],
            difficulty=recipe_data["difficulty"],
            is_published=1,
        )
        for ing in recipe_data["ingredients"]:
            recipe.ingredients.append(
                Ingredient(name=ing["name"], amount=ing["amount"], unit=ing["unit"])
            )
        recipe.tags = tag_objects
        db.add(recipe)

    db.commit()
