import pytest
from pydantic import ValidationError

from app.core.database import Base
from app.modules.categorias.models import Categoria
from app.modules.productos.models import Producto
from app.modules.productos.schemas import (
    ProductoCreate,
    ProductoResponse,
    ProductoUpdate,
)


# --- Model ---

def test_tabla_productos_creada():
    assert "productos" in Base.metadata.tables


def test_producto_persiste_con_fk(db_session):
    cat = Categoria(nombre="Bebidas")
    db_session.add(cat)
    db_session.flush()
    prod = Producto(nombre="Agua", precio=1.5, categoria_id=cat.id)
    db_session.add(prod)
    db_session.flush()
    assert prod.id is not None
    assert prod.categoria_id == cat.id


# --- Schemas ---

def test_create_schema_forbids_extra():
    with pytest.raises(ValidationError):
        ProductoCreate(nombre="Agua", precio=1.5, categoria_id=1, campo_extra="x")


def test_create_schema_requires_nombre_precio_categoria():
    with pytest.raises(ValidationError):
        ProductoCreate(nombre="Agua", precio=1.5)


def test_create_schema_descripcion_opcional():
    prod = ProductoCreate(nombre="Agua", precio=1.5, categoria_id=1)
    assert prod.descripcion is None


def test_update_schema_all_optional():
    update = ProductoUpdate()
    assert update.nombre is None
    assert update.precio is None
    assert update.categoria_id is None


def test_update_schema_forbids_extra():
    with pytest.raises(ValidationError):
        ProductoUpdate(campo_extra="x")


def test_response_schema_from_orm():
    prod = Producto(id=1, nombre="Pizza", descripcion="Margarita", precio=12.5, categoria_id=2)
    response = ProductoResponse.model_validate(prod)
    assert response.id == 1
    assert response.nombre == "Pizza"
    assert response.precio == 12.5
    assert response.categoria_id == 2


def test_response_schema_nullable_descripcion():
    prod = Producto(id=2, nombre="Agua", precio=1.5, categoria_id=1)
    response = ProductoResponse.model_validate(prod)
    assert response.descripcion is None
