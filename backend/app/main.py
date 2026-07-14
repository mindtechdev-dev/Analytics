from fastapi import FastAPI

from app.api.routes import health
from app.db.session import Base, engine
from app.models import usuario  # noqa: F401 - registra el modelo en Base.metadata

app = FastAPI(
    title="Mindtech Analytics API",
    description="Backend de la plataforma financiera auditable Mindtech",
    version="0.1.0",
)

app.include_router(health.router, tags=["health"])


@app.on_event("startup")
def on_startup():
    # Crea las tablas si no existen (solo para desarrollo inicial;
    # en adelante usar Alembic para migraciones versionadas)
    Base.metadata.create_all(bind=engine)


@app.get("/")
def root():
    return {"mensaje": "Mindtech Analytics API funcionando"}
