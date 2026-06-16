from app.core.unit_of_work import BaseUoW
from app.modules.ingredientes.models import Ingrediente
from app.modules.ingredientes.repository import IngredienteRepository


class IngredienteUoW(BaseUoW):
    def __init__(self) -> None:
        super().__init__()
        self.ingredientes = IngredienteRepository(model=Ingrediente, session=self.session)
