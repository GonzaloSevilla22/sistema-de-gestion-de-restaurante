from datetime import datetime

from sqlalchemy import Column, DateTime, Float, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base, engine


class Pedido(Base):
    __tablename__ = "pedidos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    fecha = Column(DateTime, default=datetime.utcnow, nullable=False)
    estado = Column(String, nullable=False)
    total = Column(Float, nullable=False, default=0.0)

    detalles = relationship("DetallePedido", back_populates="pedido", cascade="all, delete-orphan")


Base.metadata.create_all(engine)
