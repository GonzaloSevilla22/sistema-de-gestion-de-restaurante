from sqlalchemy.orm import Session
from app.core.database import SessionLocal


class BaseUoW:
    def __init__(self) -> None:
        self.session: Session = SessionLocal()

    def __enter__(self) -> "BaseUoW":
        return self

    def __exit__(self, exc_type: type | None, exc_val: Exception | None, exc_tb: object) -> None:
        if exc_type:
            self.session.rollback()
        else:
            self.session.commit()
        self.session.close()

    def commit(self) -> None:
        self.session.commit()

    def rollback(self) -> None:
        self.session.rollback()
