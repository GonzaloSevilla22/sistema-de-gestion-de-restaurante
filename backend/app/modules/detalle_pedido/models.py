from sqlalchemy import Column, Float, ForeignKey, Integer
from sqlalchemy.orm import relationship

from app.core.database import Base, engine
import app.modules.categorias.models  # noqa: F401 — transitive FK dependency (productos → categorias)
import app.modules.pedidos.models  # noqa: F401 — FK target must be in metadata before create_all
import app.modules.productos.models  # noqa: F401 — FK target must be in metadata before create_all


class DetallePedido(Base):
    __tablename__ = "detalle_pedido"

    id = Column(Integer, primary_key=True, autoincrement=True)
    pedido_id = Column(Integer, ForeignKey("pedidos.id"), nullable=False)
    producto_id = Column(Integer, ForeignKey("productos.id"), nullable=False)
    cantidad = Column(Integer, nullable=False)
    precio_unitario = Column(Float, nullable=False)
    subtotal = Column(Float, nullable=False)

    pedido = relationship("Pedido", back_populates="detalles")
    producto = relationship("Producto", back_populates="detalles")


Base.metadata.create_all(engine)
