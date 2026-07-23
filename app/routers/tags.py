from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.recipe import Ingredient, Tag
from app.schemas.recipe import TagCreate, TagRead

router = APIRouter(prefix="/tags", tags=["tags"])


@router.get("", response_model=list[TagRead])
def list_tags(db: Session = Depends(get_db)):
    return db.query(Tag).all()


@router.post("", response_model=TagRead, status_code=201)
def create_tag(payload: TagCreate, db: Session = Depends(get_db)):
    existing = db.query(Tag).filter(Tag.name == payload.name).first()
    if existing:
        raise HTTPException(status_code=409, detail="Tag already exists")
    tag = Tag(name=payload.name)
    db.add(tag)
    db.commit()
    db.refresh(tag)
    return tag


@router.get("/ingredients/all")
def list_all_ingredients(db: Session = Depends(get_db)):
    """List all ingredients across recipes."""
    ingredients = db.query(Ingredient).all()
    return [
        {
            "id": i.id,
            "recipe_id": i.recipe_id,
            "name": i.name,
            "amount": i.amount,
            "unit": i.unit,
        }
        for i in ingredients
    ]
