from sqlalchemy.orm import sessionmaker

from app.modules.categorias.models import Categoria
from app.modules.categorias.repository import CategoriaRepository
from app.modules.categorias.unit_of_work import CategoriaUoW


def test_uow_expone_categorias_repository(patch_uow_session):
    with CategoriaUoW() as uow:
        assert isinstance(uow.categorias, CategoriaRepository)


def test_uow_add_and_persist(patch_uow_session, test_engine):
    with CategoriaUoW() as uow:
        cat = uow.categorias.add(Categoria(nombre="Bebidas", descripcion="Frías"))
        cat_id = cat.id

    verify = sessionmaker(bind=test_engine, expire_on_commit=False)
    with verify() as vsession:
        result = vsession.get(Categoria, cat_id)
    assert result is not None
    assert result.nombre == "Bebidas"
    assert result.descripcion == "Frías"


def test_uow_categorias_get_all_empty(patch_uow_session):
    with CategoriaUoW() as uow:
        result = uow.categorias.get_all()
    assert result == []
