import pytest
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

import app.core.unit_of_work as uow_module
from app.core.database import Base
from app.core.repository import BaseRepository


class SampleItem(Base):
    __tablename__ = "test_items"
    __table_args__ = {"extend_existing": True}
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)


@pytest.fixture
def test_engine():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    yield engine
    Base.metadata.drop_all(engine)
    engine.dispose()


@pytest.fixture
def db_session(test_engine):
    factory = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)
    session = factory()
    yield session
    session.rollback()
    session.close()


@pytest.fixture
def item_repo(db_session) -> BaseRepository:
    return BaseRepository(model=SampleItem, session=db_session)


@pytest.fixture
def patch_uow_session(test_engine, monkeypatch):
    factory = sessionmaker(autocommit=False, autoflush=False, bind=test_engine, expire_on_commit=False)
    monkeypatch.setattr(uow_module, "SessionLocal", factory)
    return factory
