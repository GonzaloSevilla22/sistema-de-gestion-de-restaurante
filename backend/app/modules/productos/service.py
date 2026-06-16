from fastapi import HTTPException

from app.modules.productos.models import Producto
from app.modules.productos.schemas import ProductoCreate, ProductoUpdate
from app.modules.productos.unit_of_work import ProductoUoW


class ProductoService:
    def __init__(self, uow_factory: type[ProductoUoW] = ProductoUoW) -> None:
        self.uow_factory = uow_factory

    def listar(self) -> list[Producto]:
        with self.uow_factory() as uow:
            return uow.productos.get_all()

    def obtener(self, id: int) -> Producto:
        with self.uow_factory() as uow:
            prod = uow.productos.get_by_id(id)
        if prod is None:
            raise HTTPException(status_code=404, detail=f"Producto {id} no encontrado")
        return prod

    def crear(self, data: ProductoCreate) -> Producto:
        with self.uow_factory() as uow:
            if uow.categorias.get_by_id(data.categoria_id) is None:
                raise HTTPException(
                    status_code=404,
                    detail=f"Categoría {data.categoria_id} no encontrada",
                )
            prod = Producto(
                nombre=data.nombre,
                descripcion=data.descripcion,
                precio=data.precio,
                categoria_id=data.categoria_id,
            )
            return uow.productos.add(prod)

    def actualizar(self, id: int, data: ProductoUpdate) -> Producto:
        with self.uow_factory() as uow:
            prod = uow.productos.get_by_id(id)
            if prod is None:
                raise HTTPException(status_code=404, detail=f"Producto {id} no encontrado")
            if data.categoria_id is not None:
                if uow.categorias.get_by_id(data.categoria_id) is None:
                    raise HTTPException(
                        status_code=404,
                        detail=f"Categoría {data.categoria_id} no encontrada",
                    )
                prod.categoria_id = data.categoria_id
            if data.nombre is not None:
                prod.nombre = data.nombre
            if data.descripcion is not None:
                prod.descripcion = data.descripcion
            if data.precio is not None:
                prod.precio = data.precio
            return uow.productos.update(prod)

    def eliminar(self, id: int) -> bool:
        with self.uow_factory() as uow:
            deleted = uow.productos.delete(id)
        if not deleted:
            raise HTTPException(status_code=404, detail=f"Producto {id} no encontrado")
        return True
