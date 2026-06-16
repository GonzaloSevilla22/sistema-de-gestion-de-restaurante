from fastapi import APIRouter

from app.modules.pedidos.schemas import PedidoCreate, PedidoResponse, PedidoUpdate
from app.modules.pedidos.service import PedidoService

router = APIRouter(prefix="/pedidos", tags=["pedidos"])
_service = PedidoService()


@router.get("", response_model=list[PedidoResponse])
def listar_pedidos() -> list[PedidoResponse]:
    return _service.listar()


@router.get("/{id}", response_model=PedidoResponse)
def obtener_pedido(id: int) -> PedidoResponse:
    return _service.obtener(id)


@router.post("", response_model=PedidoResponse, status_code=201)
def crear_pedido(data: PedidoCreate) -> PedidoResponse:
    return _service.crear(data)


@router.put("/{id}", response_model=PedidoResponse)
def actualizar_pedido(id: int, data: PedidoUpdate) -> PedidoResponse:
    return _service.actualizar(id, data)


@router.delete("/{id}")
def eliminar_pedido(id: int) -> dict:
    _service.eliminar(id)
    return {"ok": True}
