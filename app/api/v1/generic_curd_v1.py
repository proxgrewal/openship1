from typing import Type, TypeVar, Generic, List, Any, cast

from fastapi import HTTPException
from sqlmodel import SQLModel, select, Session

ModelType = TypeVar("ModelType", bound=SQLModel)
CreateSchemaType = TypeVar("CreateSchemaType", bound=SQLModel)
UpdateSchemaType = TypeVar("UpdateSchemaType", bound=SQLModel)
ReadSchemaType = TypeVar("ReadSchemaType", bound=SQLModel)

class CRUDManager(Generic[ModelType, CreateSchemaType, UpdateSchemaType, ReadSchemaType]):

    def __init__(self, model: ModelType):
        self.model = model

    def get_multi(self, session: Session, skip: int = 0, limit: int = 100) -> List[ReadSchemaType]:
        statement = select(self.model).offset(skip).limit(limit)
        results = session.exec(statement).all()
        return cast(List[ModelType], results)

    def create(self, session: Session, data: CreateSchemaType) -> ReadSchemaType:
        db_obj = self.model.model_validate(data)
        session.add(db_obj)
        session.commit()
        session.refresh(db_obj)
        return db_obj

    def get(self, session: Session, id: Any) -> ModelType:
        obj = session.get(self.model, id)
        if not obj:
            raise HTTPException(status_code=404, detail="Object not found")
        return obj

    def update(self, session: Session, id: Any, obj_in: UpdateSchemaType) -> ReadSchemaType:
        db_obj = self.get(session, id) # Reuse the get logic
        update_data = obj_in.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_obj, key, value)
        session.add(db_obj)
        session.commit()
        session.refresh(db_obj)
        return db_obj
