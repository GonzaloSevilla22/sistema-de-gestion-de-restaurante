from datetime import datetime

import pytest
from pydantic import ValidationError

from app.core.database import Base
from app.modules.pedidos.models import Pedido
from app.modules.pedidos.schemas import PedidoCreate, PedidoResponse, PedidoUpdate


# --- Model ---

def test_tabla_pedidos_creada():
    assert "pedidos" in Base.metadata.tables


def test_crear_pedido_persiste_campos(db_session):
    pedido = Pedido(estado="pendiente", total=100.0)
    db_session.add(pedido)
    db_session.flush()
    assert pedido.id is not None
    assert pedido.estado == "pendiente"
    assert pedido.total == 100.0


def test_pedido_fecha_auto_asignada(db_session):
    pedido = Pedido(estado="pendiente", total=0.0)
    db_session.add(pedido)
    db_session.flush()
    assert pedido.fecha is not None
    assert isinstance(pedido.fecha, datetime)


# --- Schemas ---

def test_create_schema_forbids_extra():
    with pytest.raises(ValidationError):
        PedidoCreate(estado="pendiente", total=0.0, campo_extra="x")


def test_create_schema_requires_estado():
    with pytest.raises(ValidationError):
        PedidoCreate()


def test_create_schema_total_default_cero():
    p = PedidoCreate(estado="pendiente")
    assert p.total == 0.0


def test_update_schema_all_optional():
    update = PedidoUpdate()
    assert update.estado is None
    assert update.total is None


def test_update_schema_forbids_extra():
    with pytest.raises(ValidationError):
        PedidoUpdate(campo_extra="x")


def test_response_schema_from_orm(db_session):
    pedido = Pedido(estado="confirmado", total=250.0)
    db_session.add(pedido)
    db_session.flush()
    response = PedidoResponse.model_validate(pedido)
    assert response.id == pedido.id
    assert response.estado == "confirmado"
    assert response.total == 250.0
    assert isinstance(response.fecha, datetime)
