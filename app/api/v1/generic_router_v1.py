from typing import Type, TypeVar, List, Any
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, SQLModel
from app.core.db import get_session
from app.api.v1.generic_curd_v1 import CRUDManager

# Define TypeVars
M = TypeVar("M", bound=SQLModel)  # Model
C = TypeVar("C", bound=SQLModel)  # Create Schema
U = TypeVar("U", bound=SQLModel)  # Update Schema
R = TypeVar("R", bound=SQLModel)  # Read Schema


def create_crud_router(
        model: Type[M],
        create_schema: Type[C],
        update_schema: Type[U],
        read_schema: Type[R],
        path: str,
        tags: List[str]
) -> APIRouter:
    router = APIRouter(prefix=path, tags=tags)
    crud = CRUDManager[model, create_schema, update_schema, read_schema](model)

    @router.get("/", response_model=List[read_schema])
    def read_multi(session: Session = Depends(get_session), skip: int = 0, limit: int = 100):
        return crud.get_multi(session, skip=skip, limit=limit)

    @router.post("/", response_model=read_schema)
    def create(payload: create_schema, session: Session = Depends(get_session)):
        return crud.create(session, payload)

    @router.get("/{id}", response_model=read_schema)
    def read_one(id: int, session: Session = Depends(get_session)):
        return crud.get(session, id)

    @router.patch("/{id}", response_model=read_schema)
    def update(id: int, payload: update_schema, session: Session = Depends(get_session)):
        return crud.update(session, id, payload)

    return router