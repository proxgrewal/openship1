# app/core/db.py
from sqlalchemy.orm import sessionmaker
from sqlmodel import create_engine, Session
from app.core.config import settings

sqlite_url = f"{settings.DATABASE_URL}"

# check_same_thread=False is required for SQLite in FastAPI
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})

def get_session():
    with Session(engine) as session:
        yield session

