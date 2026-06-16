from fastapi import APIRouter

from app.modules.ingredientes.schemas import (
    IngredienteCreate,
    IngredienteResponse,
    IngredienteUpdate,
)
from app.modules.ingredientes.service import IngredienteService

router = APIRouter(prefix="/ingredientes", tags=["ingredientes"])
_service = IngredienteService()


@router.get("", response_model=list[IngredienteResponse])
def listar_ingredientes() -> list[IngredienteResponse]:
    return _service.listar()


@router.get("/{id}", response_model=IngredienteResponse)
def obtener_ingrediente(id: int) -> IngredienteResponse:
    return _service.obtener(id)


@router.post("", response_model=IngredienteResponse, status_code=201)
def crear_ingrediente(data: IngredienteCreate) -> IngredienteResponse:
    return _service.crear(data)


@router.put("/{id}", response_model=IngredienteResponse)
def actualizar_ingrediente(id: int, data: IngredienteUpdate) -> IngredienteResponse:
    return _service.actualizar(id, data)


@router.delete("/{id}")
def eliminar_ingrediente(id: int) -> dict:
    _service.eliminar(id)
    return {"ok": True}
