from app.core.unit_of_work import BaseUoW
from app.modules.detalle_pedido.models import DetallePedido
from app.modules.detalle_pedido.repository import DetallePedidoRepository


class DetallePedidoUoW(BaseUoW):
    def __init__(self) -> None:
        super().__init__()
        self.detalles = DetallePedidoRepository(model=DetallePedido, session=self.session)
