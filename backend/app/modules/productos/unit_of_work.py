from app.core.unit_of_work import BaseUoW
from app.modules.categorias.models import Categoria
from app.modules.categorias.repository import CategoriaRepository
from app.modules.productos.models import Producto
from app.modules.productos.repository import ProductoRepository


class ProductoUoW(BaseUoW):
    def __init__(self) -> None:
        super().__init__()
        self.productos = ProductoRepository(model=Producto, session=self.session)
        self.categorias = CategoriaRepository(model=Categoria, session=self.session)
