from sqlalchemy import Column, Float, ForeignKey, Integer, String, Table, Text
from sqlalchemy.orm import relationship

from app.database import Base

recipe_tags = Table(
    "recipe_tags",
    Base.metadata,
    Column("recipe_id", Integer, ForeignKey("recipes.id"), primary_key=True),
    Column("tag_id", Integer, ForeignKey("tags.id"), primary_key=True),
)


class Tag(Base):
    __tablename__ = "tags"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)

    recipes = relationship("Recipe", secondary=recipe_tags, back_populates="tags")


class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False, index=True)
    description = Column(Text, default="")
    prep_time_min = Column(Integer, default=0)
    cook_time_min = Column(Integer, default=0)
    servings = Column(Integer, default=1)
    protein_g = Column(Float, default=0.0)
    calories = Column(Integer, default=0)
    difficulty = Column(String(20), default="easy")
    is_published = Column(Integer, default=1)

    ingredients = relationship(
        "Ingredient", back_populates="recipe", cascade="all, delete-orphan"
    )
    tags = relationship("Tag", secondary=recipe_tags, back_populates="recipes")


class Ingredient(Base):
    __tablename__ = "ingredients"

    id = Column(Integer, primary_key=True, index=True)
    recipe_id = Column(Integer, ForeignKey("recipes.id"), nullable=False)
    name = Column(String(200), nullable=False)
    amount = Column(Float, default=0.0)
    unit = Column(String(50), default="g")

    recipe = relationship("Recipe", back_populates="ingredients")
