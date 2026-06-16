from app.core.unit_of_work import BaseUoW
from app.modules.pedidos.models import Pedido
from app.modules.pedidos.repository import PedidoRepository


class PedidoUoW(BaseUoW):
    def __init__(self) -> None:
        super().__init__()
        self.pedidos = PedidoRepository(model=Pedido, session=self.session)
