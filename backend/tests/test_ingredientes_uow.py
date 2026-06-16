from sqlalchemy.orm import sessionmaker

from app.modules.ingredientes.models import Ingrediente
from app.modules.ingredientes.repository import IngredienteRepository
from app.modules.ingredientes.unit_of_work import IngredienteUoW


def test_uow_expone_ingredientes_repository(patch_uow_session):
    with IngredienteUoW() as uow:
        assert isinstance(uow.ingredientes, IngredienteRepository)


def test_uow_add_and_persist(patch_uow_session, test_engine):
    with IngredienteUoW() as uow:
        ing = uow.ingredientes.add(Ingrediente(nombre="Harina", unidad="kg", stock=50.0))
        ing_id = ing.id

    verify = sessionmaker(bind=test_engine, expire_on_commit=False)
    with verify() as vsession:
        result = vsession.get(Ingrediente, ing_id)
    assert result is not None
    assert result.nombre == "Harina"
    assert result.unidad == "kg"


def test_uow_ingredientes_get_all_empty(patch_uow_session):
    with IngredienteUoW() as uow:
        result = uow.ingredientes.get_all()
    assert result == []
