from fastapi import HTTPException

from app.modules.detalle_pedido.models import DetallePedido
from app.modules.detalle_pedido.schemas import DetallePedidoCreate, DetallePedidoUpdate
from app.modules.detalle_pedido.unit_of_work import DetallePedidoUoW
from app.modules.pedidos.unit_of_work import PedidoUoW
from app.modules.productos.unit_of_work import ProductoUoW


class DetallePedidoService:
    def __init__(self, uow_factory: type[DetallePedidoUoW] = DetallePedidoUoW) -> None:
        self.uow_factory = uow_factory

    def listar(self) -> list[DetallePedido]:
        with self.uow_factory() as uow:
            return uow.detalles.get_all()

    def obtener(self, id: int) -> DetallePedido:
        with self.uow_factory() as uow:
            detalle = uow.detalles.get_by_id(id)
        if detalle is None:
            raise HTTPException(status_code=404, detail=f"DetallePedido {id} no encontrado")
        return detalle

    def crear(self, data: DetallePedidoCreate) -> DetallePedido:
        with PedidoUoW() as uow:
            if uow.pedidos.get_by_id(data.pedido_id) is None:
                raise HTTPException(status_code=404, detail=f"Pedido {data.pedido_id} no encontrado")
        with ProductoUoW() as uow:
            if uow.productos.get_by_id(data.producto_id) is None:
                raise HTTPException(status_code=404, detail=f"Producto {data.producto_id} no encontrado")
        subtotal = data.cantidad * data.precio_unitario
        with self.uow_factory() as uow:
            detalle = DetallePedido(
                pedido_id=data.pedido_id,
                producto_id=data.producto_id,
                cantidad=data.cantidad,
                precio_unitario=data.precio_unitario,
                subtotal=subtotal,
            )
            return uow.detalles.add(detalle)

    def actualizar(self, id: int, data: DetallePedidoUpdate) -> DetallePedido:
        with self.uow_factory() as uow:
            detalle = uow.detalles.get_by_id(id)
            if detalle is None:
                raise HTTPException(status_code=404, detail=f"DetallePedido {id} no encontrado")
            if data.cantidad is not None:
                detalle.cantidad = data.cantidad
            if data.precio_unitario is not None:
                detalle.precio_unitario = data.precio_unitario
            detalle.subtotal = detalle.cantidad * detalle.precio_unitario
            return uow.detalles.update(detalle)

    def eliminar(self, id: int) -> bool:
        with self.uow_factory() as uow:
            deleted = uow.detalles.delete(id)
        if not deleted:
            raise HTTPException(status_code=404, detail=f"DetallePedido {id} no encontrado")
        return True
