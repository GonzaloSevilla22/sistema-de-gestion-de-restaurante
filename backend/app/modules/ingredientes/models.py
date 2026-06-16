from sqlalchemy import Column, Float, Integer, String

from app.core.database import Base


class Ingrediente(Base):
    __tablename__ = "ingredientes"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String, nullable=False)
    unidad = Column(String, nullable=False)
    stock = Column(Float, nullable=True)
