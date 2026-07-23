from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.database import Base, SessionLocal, engine
from app.routers import health, recipes, tags
from app.seed import seed_database

STATIC_DIR = Path(__file__).parent / "static"


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        seed_database(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="ProteinChef",
    description="Учебное API для книги белковых рецептов. Содержит намеренные баги для курса тестирования.",
    version="1.0.0",
    lifespan=lifespan,
)

app.include_router(health.router)
app.include_router(recipes.router)
app.include_router(tags.router)

if STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/")
def root():
    index = STATIC_DIR / "index.html"
    if index.exists():
        return FileResponse(index)
    return {
        "message": "ProteinChef API",
        "docs": "/docs",
        "health": "/health",
    }
