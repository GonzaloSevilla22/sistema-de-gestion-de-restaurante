import pytest
from pydantic import ValidationError

from app.core.database import Base
from app.modules.ingredientes.models import Ingrediente
from app.modules.ingredientes.schemas import (
    IngredienteCreate,
    IngredienteResponse,
    IngredienteUpdate,
)


# --- Model ---

def test_tabla_ingredientes_creada():
    assert "ingredientes" in Base.metadata.tables


def test_ingrediente_persiste_en_db(db_session):
    ing = Ingrediente(nombre="Harina", unidad="kg", stock=50.0)
    db_session.add(ing)
    db_session.flush()
    assert ing.id is not None


# --- Schemas ---

def test_create_schema_forbids_extra():
    with pytest.raises(ValidationError):
        IngredienteCreate(nombre="Harina", unidad="kg", campo_extra="x")


def test_create_schema_requires_nombre_y_unidad():
    with pytest.raises(ValidationError):
        IngredienteCreate(nombre="Harina")


def test_create_schema_stock_opcional():
    ing = IngredienteCreate(nombre="Sal", unidad="gr")
    assert ing.stock is None


def test_update_schema_all_optional():
    update = IngredienteUpdate()
    assert update.nombre is None
    assert update.unidad is None
    assert update.stock is None


def test_update_schema_forbids_extra():
    with pytest.raises(ValidationError):
        IngredienteUpdate(campo_extra="x")


def test_response_schema_from_orm():
    ing = Ingrediente(id=1, nombre="Tomate", unidad="kg", stock=20.0)
    response = IngredienteResponse.model_validate(ing)
    assert response.id == 1
    assert response.nombre == "Tomate"
    assert response.unidad == "kg"
    assert response.stock == 20.0


def test_response_schema_nullable_stock():
    ing = Ingrediente(id=2, nombre="Sal", unidad="gr")
    response = IngredienteResponse.model_validate(ing)
    assert response.stock is None
