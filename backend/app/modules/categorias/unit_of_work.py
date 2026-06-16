from app.core.unit_of_work import BaseUoW
from app.modules.categorias.models import Categoria
from app.modules.categorias.repository import CategoriaRepository


class CategoriaUoW(BaseUoW):
    def __init__(self) -> None:
        super().__init__()
        self.categorias = CategoriaRepository(model=Categoria, session=self.session)
