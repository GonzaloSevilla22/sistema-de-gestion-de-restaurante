from fastapi import APIRouter

from app.modules.productos.schemas import ProductoCreate, ProductoResponse, ProductoUpdate
from app.modules.productos.service import ProductoService

router = APIRouter(prefix="/productos", tags=["productos"])
_service = ProductoService()


@router.get("", response_model=list[ProductoResponse])
def listar_productos() -> list[ProductoResponse]:
    return _service.listar()


@router.get("/{id}", response_model=ProductoResponse)
def obtener_producto(id: int) -> ProductoResponse:
    return _service.obtener(id)


@router.post("", response_model=ProductoResponse, status_code=201)
def crear_producto(data: ProductoCreate) -> ProductoResponse:
    return _service.crear(data)


@router.put("/{id}", response_model=ProductoResponse)
def actualizar_producto(id: int, data: ProductoUpdate) -> ProductoResponse:
    return _service.actualizar(id, data)


@router.delete("/{id}")
def eliminar_producto(id: int) -> dict:
    _service.eliminar(id)
    return {"ok": True}
