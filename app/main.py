from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlmodel import SQLModel
from starlette import status

from app.api.v1.routes import router
from app.api.health import router as health_router
from app.core.config import settings
from app.core.db import engine
from app.models.order import ReadOrder

app = FastAPI(
    title="Route Optimization API",
    version="1.0.0",
    docs_url="/docs" if settings.DEBUG else None,
    redoc_url=None
)
app.include_router(router, prefix="/api/v1")
app.include_router(health_router)