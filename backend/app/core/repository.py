from typing import Generic, TypeVar, Type
from sqlalchemy.orm import Session

T = TypeVar("T")


class BaseRepository(Generic[T]):
    def __init__(self, model: Type[T], session: Session) -> None:
        self.model = model
        self.session = session

    def get_all(self) -> list[T]:
        return self.session.query(self.model).all()

    def get_by_id(self, id: int) -> T | None:
        return self.session.query(self.model).filter(self.model.id == id).first()

    def add(self, entity: T) -> T:
        self.session.add(entity)
        self.session.flush()
        self.session.refresh(entity)
        return entity

    def update(self, entity: T) -> T:
        self.session.flush()
        self.session.refresh(entity)
        return entity

    def delete(self, id: int) -> bool:
        entity = self.get_by_id(id)
        if entity is None:
            return False
        self.session.delete(entity)
        self.session.flush()
        return True
