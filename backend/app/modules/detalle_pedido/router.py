from fastapi import APIRouter

from app.modules.detalle_pedido.schemas import DetallePedidoCreate, DetallePedidoResponse, DetallePedidoUpdate
from app.modules.detalle_pedido.service import DetallePedidoService

router = APIRouter(prefix="/detalle-pedido", tags=["detalle-pedido"])
_service = DetallePedidoService()


@router.get("", response_model=list[DetallePedidoResponse])
def listar_detalles() -> list[DetallePedidoResponse]:
    return _service.listar()


@router.get("/{id}", response_model=DetallePedidoResponse)
def obtener_detalle(id: int) -> DetallePedidoResponse:
    return _service.obtener(id)


@router.post("", response_model=DetallePedidoResponse, status_code=201)
def crear_detalle(data: DetallePedidoCreate) -> DetallePedidoResponse:
    return _service.crear(data)


@router.put("/{id}", response_model=DetallePedidoResponse)
def actualizar_detalle(id: int, data: DetallePedidoUpdate) -> DetallePedidoResponse:
    return _service.actualizar(id, data)


@router.delete("/{id}", status_code=204)
def eliminar_detalle(id: int) -> None:
    _service.eliminar(id)
