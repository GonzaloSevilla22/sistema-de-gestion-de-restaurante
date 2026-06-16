import pytest
from fastapi import HTTPException

from app.modules.pedidos.schemas import PedidoCreate, PedidoUpdate
from app.modules.pedidos.service import PedidoService


def test_listar_retorna_lista_vacia(patch_uow_session):
    service = PedidoService()
    assert service.listar() == []


def test_obtener_no_existente_lanza_404(patch_uow_session):
    service = PedidoService()
    with pytest.raises(HTTPException) as exc:
        service.obtener(9999)
    assert exc.value.status_code == 404


def test_crear_pedido_estado_valido(patch_uow_session):
    service = PedidoService()
    pedido = service.crear(PedidoCreate(estado="pendiente", total=0.0))
    assert pedido.id is not None
    assert pedido.estado == "pendiente"
    assert pedido.total == 0.0


def test_crear_pedido_estado_invalido_lanza_422(patch_uow_session):
    service = PedidoService()
    with pytest.raises(HTTPException) as exc:
        service.crear(PedidoCreate(estado="desconocido", total=0.0))
    assert exc.value.status_code == 422


def test_crear_todos_los_estados_validos(patch_uow_session):
    service = PedidoService()
    for estado in ("pendiente", "confirmado", "entregado", "cancelado"):
        pedido = service.crear(PedidoCreate(estado=estado, total=0.0))
        assert pedido.estado == estado


def test_obtener_pedido_existente(patch_uow_session):
    service = PedidoService()
    created = service.crear(PedidoCreate(estado="pendiente", total=50.0))
    found = service.obtener(created.id)
    assert found.estado == "pendiente"
    assert found.total == 50.0


def test_actualizar_estado(patch_uow_session):
    service = PedidoService()
    pedido = service.crear(PedidoCreate(estado="pendiente", total=0.0))
    updated = service.actualizar(pedido.id, PedidoUpdate(estado="confirmado"))
    assert updated.estado == "confirmado"
    assert updated.total == 0.0


def test_actualizar_total(patch_uow_session):
    service = PedidoService()
    pedido = service.crear(PedidoCreate(estado="pendiente", total=0.0))
    updated = service.actualizar(pedido.id, PedidoUpdate(total=150.0))
    assert updated.total == 150.0
    assert updated.estado == "pendiente"


def test_actualizar_estado_invalido_lanza_422(patch_uow_session):
    service = PedidoService()
    pedido = service.crear(PedidoCreate(estado="pendiente", total=0.0))
    with pytest.raises(HTTPException) as exc:
        service.actualizar(pedido.id, PedidoUpdate(estado="archivado"))
    assert exc.value.status_code == 422


def test_actualizar_no_existente_lanza_404(patch_uow_session):
    service = PedidoService()
    with pytest.raises(HTTPException) as exc:
        service.actualizar(9999, PedidoUpdate(estado="confirmado"))
    assert exc.value.status_code == 404


def test_eliminar_pedido(patch_uow_session):
    service = PedidoService()
    pedido = service.crear(PedidoCreate(estado="pendiente", total=0.0))
    result = service.eliminar(pedido.id)
    assert result is True
    with pytest.raises(HTTPException) as exc:
        service.obtener(pedido.id)
    assert exc.value.status_code == 404


def test_eliminar_no_existente_lanza_404(patch_uow_session):
    service = PedidoService()
    with pytest.raises(HTTPException) as exc:
        service.eliminar(9999)
    assert exc.value.status_code == 404
