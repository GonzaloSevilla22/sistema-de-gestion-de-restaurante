from fastapi import HTTPException

from app.modules.pedidos.models import Pedido
from app.modules.pedidos.schemas import PedidoCreate, PedidoUpdate
from app.modules.pedidos.unit_of_work import PedidoUoW

ESTADOS_VALIDOS = {"pendiente", "confirmado", "entregado", "cancelado"}


class PedidoService:
    def __init__(self, uow_factory: type[PedidoUoW] = PedidoUoW) -> None:
        self.uow_factory = uow_factory

    def listar(self) -> list[Pedido]:
        with self.uow_factory() as uow:
            return uow.pedidos.get_all()

    def obtener(self, id: int) -> Pedido:
        with self.uow_factory() as uow:
            pedido = uow.pedidos.get_by_id(id)
        if pedido is None:
            raise HTTPException(status_code=404, detail=f"Pedido {id} no encontrado")
        return pedido

    def crear(self, data: PedidoCreate) -> Pedido:
        if data.estado not in ESTADOS_VALIDOS:
            raise HTTPException(
                status_code=422,
                detail=f"Estado '{data.estado}' inválido. Valores permitidos: {sorted(ESTADOS_VALIDOS)}",
            )
        with self.uow_factory() as uow:
            pedido = Pedido(estado=data.estado, total=data.total)
            return uow.pedidos.add(pedido)

    def actualizar(self, id: int, data: PedidoUpdate) -> Pedido:
        if data.estado is not None and data.estado not in ESTADOS_VALIDOS:
            raise HTTPException(
                status_code=422,
                detail=f"Estado '{data.estado}' inválido. Valores permitidos: {sorted(ESTADOS_VALIDOS)}",
            )
        with self.uow_factory() as uow:
            pedido = uow.pedidos.get_by_id(id)
            if pedido is None:
                raise HTTPException(status_code=404, detail=f"Pedido {id} no encontrado")
            if data.estado is not None:
                pedido.estado = data.estado
            if data.total is not None:
                pedido.total = data.total
            return uow.pedidos.update(pedido)

    def eliminar(self, id: int) -> bool:
        with self.uow_factory() as uow:
            deleted = uow.pedidos.delete(id)
        if not deleted:
            raise HTTPException(status_code=404, detail=f"Pedido {id} no encontrado")
        return True
