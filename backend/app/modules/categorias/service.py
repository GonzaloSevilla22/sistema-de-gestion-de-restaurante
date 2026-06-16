from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError

from app.modules.categorias.models import Categoria
from app.modules.categorias.schemas import CategoriaCreate, CategoriaUpdate
from app.modules.categorias.unit_of_work import CategoriaUoW


class CategoriaService:
    def __init__(self, uow_factory: type[CategoriaUoW] = CategoriaUoW) -> None:
        self.uow_factory = uow_factory

    def listar(self) -> list[Categoria]:
        with self.uow_factory() as uow:
            return uow.categorias.get_all()

    def obtener(self, id: int) -> Categoria:
        with self.uow_factory() as uow:
            cat = uow.categorias.get_by_id(id)
        if cat is None:
            raise HTTPException(status_code=404, detail=f"Categoría {id} no encontrada")
        return cat

    def crear(self, data: CategoriaCreate) -> Categoria:
        try:
            with self.uow_factory() as uow:
                cat = Categoria(nombre=data.nombre, descripcion=data.descripcion)
                return uow.categorias.add(cat)
        except IntegrityError:
            raise HTTPException(
                status_code=409, detail=f"Ya existe una categoría con nombre '{data.nombre}'"
            )

    def actualizar(self, id: int, data: CategoriaUpdate) -> Categoria:
        with self.uow_factory() as uow:
            cat = uow.categorias.get_by_id(id)
            if cat is None:
                raise HTTPException(status_code=404, detail=f"Categoría {id} no encontrada")
            if data.nombre is not None:
                cat.nombre = data.nombre
            if data.descripcion is not None:
                cat.descripcion = data.descripcion
            return uow.categorias.update(cat)

    def eliminar(self, id: int) -> bool:
        with self.uow_factory() as uow:
            deleted = uow.categorias.delete(id)
        if not deleted:
            raise HTTPException(status_code=404, detail=f"Categoría {id} no encontrada")
        return True
