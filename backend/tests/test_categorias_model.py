import pytest
from pydantic import ValidationError
from sqlalchemy.exc import IntegrityError

from app.core.database import Base
from app.modules.categorias.models import Categoria
from app.modules.categorias.schemas import CategoriaCreate, CategoriaResponse, CategoriaUpdate


# --- Model ---

def test_tabla_categorias_creada():
    assert "categorias" in Base.metadata.tables


def test_nombre_unique_constraint(db_session):
    db_session.add(Categoria(nombre="Bebidas"))
    db_session.flush()
    db_session.add(Categoria(nombre="Bebidas"))
    with pytest.raises(IntegrityError):
        db_session.flush()


# --- Schemas ---

def test_create_schema_forbids_extra():
    with pytest.raises(ValidationError):
        CategoriaCreate(nombre="Bebidas", campo_extra="x")


def test_create_schema_requires_nombre():
    with pytest.raises(ValidationError):
        CategoriaCreate()


def test_update_schema_all_optional():
    update = CategoriaUpdate()
    assert update.nombre is None
    assert update.descripcion is None


def test_update_schema_forbids_extra():
    with pytest.raises(ValidationError):
        CategoriaUpdate(campo_extra="x")


def test_response_schema_from_orm():
    cat = Categoria(id=1, nombre="Bebidas", descripcion="Frías y calientes")
    response = CategoriaResponse.model_validate(cat)
    assert response.id == 1
    assert response.nombre == "Bebidas"
    assert response.descripcion == "Frías y calientes"


def test_response_schema_nullable_descripcion():
    cat = Categoria(id=2, nombre="Postres")
    response = CategoriaResponse.model_validate(cat)
    assert response.descripcion is None
