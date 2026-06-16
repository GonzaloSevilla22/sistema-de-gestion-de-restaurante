import pytest
from fastapi import HTTPException

from app.modules.categorias.schemas import CategoriaCreate
from app.modules.categorias.service import CategoriaService
from app.modules.detalle_pedido.schemas import DetallePedidoCreate, DetallePedidoUpdate
from app.modules.detalle_pedido.service import DetallePedidoService
from app.modules.pedidos.schemas import PedidoCreate
from app.modules.pedidos.service import PedidoService
from app.modules.productos.schemas import ProductoCreate
from app.modules.productos.service import ProductoService


@pytest.fixture
def setup_pedido_y_producto(patch_uow_session):
    cat = CategoriaService().crear(CategoriaCreate(nombre="Cat", descripcion=None))
    prod = ProductoService().crear(ProductoCreate(nombre="Prod", descripcion=None, precio=10.0, categoria_id=cat.id))
    ped = PedidoService().crear(PedidoCreate(estado="pendiente", total=0.0))
    return ped, prod


def test_listar_retorna_lista_vacia(patch_uow_session):
    service = DetallePedidoService()
    assert service.listar() == []


def test_obtener_no_existente_lanza_404(patch_uow_session):
    service = DetallePedidoService()
    with pytest.raises(HTTPException) as exc:
        service.obtener(9999)
    assert exc.value.status_code == 404


def test_crear_calcula_subtotal(setup_pedido_y_producto):
    ped, prod = setup_pedido_y_producto
    service = DetallePedidoService()
    detalle = service.crear(
        DetallePedidoCreate(pedido_id=ped.id, producto_id=prod.id, cantidad=3, precio_unitario=10.0)
    )
    assert detalle.subtotal == 30.0


def test_crear_detalle_tiene_id(setup_pedido_y_producto):
    ped, prod = setup_pedido_y_producto
    service = DetallePedidoService()
    detalle = service.crear(
        DetallePedidoCreate(pedido_id=ped.id, producto_id=prod.id, cantidad=2, precio_unitario=5.0)
    )
    assert detalle.id is not None
    assert detalle.pedido_id == ped.id
    assert detalle.producto_id == prod.id


def test_crear_pedido_inexistente_lanza_404(patch_uow_session):
    service = DetallePedidoService()
    with pytest.raises(HTTPException) as exc:
        service.crear(
            DetallePedidoCreate(pedido_id=9999, producto_id=1, cantidad=1, precio_unitario=1.0)
        )
    assert exc.value.status_code == 404


def test_crear_producto_inexistente_lanza_404(setup_pedido_y_producto):
    ped, _ = setup_pedido_y_producto
    service = DetallePedidoService()
    with pytest.raises(HTTPException) as exc:
        service.crear(
            DetallePedidoCreate(pedido_id=ped.id, producto_id=9999, cantidad=1, precio_unitario=1.0)
        )
    assert exc.value.status_code == 404


def test_obtener_existente(setup_pedido_y_producto):
    ped, prod = setup_pedido_y_producto
    service = DetallePedidoService()
    created = service.crear(
        DetallePedidoCreate(pedido_id=ped.id, producto_id=prod.id, cantidad=1, precio_unitario=20.0)
    )
    found = service.obtener(created.id)
    assert found.subtotal == 20.0


def test_actualizar_recalcula_subtotal(setup_pedido_y_producto):
    ped, prod = setup_pedido_y_producto
    service = DetallePedidoService()
    detalle = service.crear(
        DetallePedidoCreate(pedido_id=ped.id, producto_id=prod.id, cantidad=2, precio_unitario=5.0)
    )
    updated = service.actualizar(detalle.id, DetallePedidoUpdate(cantidad=4))
    assert updated.subtotal == 20.0


def test_actualizar_precio_unitario_recalcula(setup_pedido_y_producto):
    ped, prod = setup_pedido_y_producto
    service = DetallePedidoService()
    detalle = service.crear(
        DetallePedidoCreate(pedido_id=ped.id, producto_id=prod.id, cantidad=2, precio_unitario=5.0)
    )
    updated = service.actualizar(detalle.id, DetallePedidoUpdate(precio_unitario=15.0))
    assert updated.subtotal == 30.0


def test_actualizar_no_existente_lanza_404(patch_uow_session):
    service = DetallePedidoService()
    with pytest.raises(HTTPException) as exc:
        service.actualizar(9999, DetallePedidoUpdate(cantidad=1))
    assert exc.value.status_code == 404


def test_eliminar_detalle(setup_pedido_y_producto):
    ped, prod = setup_pedido_y_producto
    service = DetallePedidoService()
    detalle = service.crear(
        DetallePedidoCreate(pedido_id=ped.id, producto_id=prod.id, cantidad=1, precio_unitario=10.0)
    )
    assert service.eliminar(detalle.id) is True
    with pytest.raises(HTTPException) as exc:
        service.obtener(detalle.id)
    assert exc.value.status_code == 404


def test_eliminar_no_existente_lanza_404(patch_uow_session):
    service = DetallePedidoService()
    with pytest.raises(HTTPException) as exc:
        service.eliminar(9999)
    assert exc.value.status_code == 404
