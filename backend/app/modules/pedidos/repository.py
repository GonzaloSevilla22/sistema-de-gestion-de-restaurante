from sqlalchemy.orm import selectinload

from app.core.repository import BaseRepository
from app.modules.pedidos.models import Pedido


class PedidoRepository(BaseRepository[Pedido]):
    def get_all(self) -> list[Pedido]:
        return (
            self.session.query(Pedido)
            .options(selectinload(Pedido.detalles))
            .all()
        )

    def get_by_id(self, id: int) -> Pedido | None:
        return (
            self.session.query(Pedido)
            .options(selectinload(Pedido.detalles))
            .filter(Pedido.id == id)
            .first()
        )

    def add(self, entity: Pedido) -> Pedido:
        super().add(entity)
        return self.get_by_id(entity.id)

    def update(self, entity: Pedido) -> Pedido:
        super().update(entity)
        return self.get_by_id(entity.id)
