from fastapi import HTTPException

from app.modules.ingredientes.models import Ingrediente
from app.modules.ingredientes.schemas import IngredienteCreate, IngredienteUpdate
from app.modules.ingredientes.unit_of_work import IngredienteUoW


class IngredienteService:
    def __init__(self, uow_factory: type[IngredienteUoW] = IngredienteUoW) -> None:
        self.uow_factory = uow_factory

    def listar(self) -> list[Ingrediente]:
        with self.uow_factory() as uow:
            return uow.ingredientes.get_all()

    def obtener(self, id: int) -> Ingrediente:
        with self.uow_factory() as uow:
            ing = uow.ingredientes.get_by_id(id)
        if ing is None:
            raise HTTPException(status_code=404, detail=f"Ingrediente {id} no encontrado")
        return ing

    def crear(self, data: IngredienteCreate) -> Ingrediente:
        with self.uow_factory() as uow:
            ing = Ingrediente(nombre=data.nombre, unidad=data.unidad, stock=data.stock)
            return uow.ingredientes.add(ing)

    def actualizar(self, id: int, data: IngredienteUpdate) -> Ingrediente:
        with self.uow_factory() as uow:
            ing = uow.ingredientes.get_by_id(id)
            if ing is None:
                raise HTTPException(status_code=404, detail=f"Ingrediente {id} no encontrado")
            if data.nombre is not None:
                ing.nombre = data.nombre
            if data.unidad is not None:
                ing.unidad = data.unidad
            if data.stock is not None:
                ing.stock = data.stock
            return uow.ingredientes.update(ing)

    def eliminar(self, id: int) -> bool:
        with self.uow_factory() as uow:
            deleted = uow.ingredientes.delete(id)
        if not deleted:
            raise HTTPException(status_code=404, detail=f"Ingrediente {id} no encontrado")
        return True
