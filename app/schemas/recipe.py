from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class IngredientCreate(BaseModel):
    name: str
    amount: float = 0.0
    unit: str = "g"


class IngredientRead(IngredientCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)


class TagCreate(BaseModel):
    name: str


class TagRead(TagCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)


class RecipeCreate(BaseModel):
    title: str
    description: str = ""
    prep_time_min: int = 0
    cook_time_min: int = 0
    servings: int = 1
    protein_g: float = 0.0
    calories: int = 0
    difficulty: str = "easy"
    is_published: bool = True
    ingredients: list[IngredientCreate] = Field(default_factory=list)
    tag_ids: list[int] = Field(default_factory=list)


class RecipeUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    prep_time_min: Optional[int] = None
    cook_time_min: Optional[int] = None
    servings: Optional[int] = None
    protein_g: Optional[float] = None
    calories: Optional[int] = None
    difficulty: Optional[str] = None
    is_published: Optional[bool] = None
    tag_ids: Optional[list[int]] = None


class RecipeRead(BaseModel):
    id: int
    title: str
    description: str
    prep_time_min: int
    cook_time_min: int
    servings: int
    protein_g: float
    calories: int
    difficulty: str
    is_published: bool
    ingredients: list[IngredientRead] = Field(default_factory=list)
    tags: list[TagRead] = Field(default_factory=list)
    model_config = ConfigDict(from_attributes=True)
