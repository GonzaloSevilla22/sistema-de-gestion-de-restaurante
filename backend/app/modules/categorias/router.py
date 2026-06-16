from fastapi import APIRouter

from app.modules.categorias.schemas import CategoriaCreate, CategoriaResponse, CategoriaUpdate
from app.modules.categorias.service import CategoriaService

router = APIRouter(prefix="/categorias", tags=["categorias"])
_service = CategoriaService()


@router.get("", response_model=list[CategoriaResponse])
def listar_categorias() -> list[CategoriaResponse]:
    return _service.listar()


@router.get("/{id}", response_model=CategoriaResponse)
def obtener_categoria(id: int) -> CategoriaResponse:
    return _service.obtener(id)


@router.post("", response_model=CategoriaResponse, status_code=201)
def crear_categoria(data: CategoriaCreate) -> CategoriaResponse:
    return _service.crear(data)


@router.put("/{id}", response_model=CategoriaResponse)
def actualizar_categoria(id: int, data: CategoriaUpdate) -> CategoriaResponse:
    return _service.actualizar(id, data)


@router.delete("/{id}")
def eliminar_categoria(id: int) -> dict:
    _service.eliminar(id)
    return {"ok": True}
