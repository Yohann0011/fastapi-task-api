from fastapi import FastAPI
from app.api.routers import auth, tasks  # ← asegúrate de importar 'auth'
from app.db.base import Base
from app.db.session import engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Prueba Técnica Backend - Lógika",
    description="API de gestión de tareas con autenticación JWT",
    version="1.0.0"
)

app.include_router(auth.router, prefix="/auth")   # ← agrega esta línea
app.include_router(tasks.router, prefix="/tasks")  # lo agregaremos después