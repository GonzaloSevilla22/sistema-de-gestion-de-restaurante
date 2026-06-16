from sqlalchemy import inspect

from app.modules.detalle_pedido.models import DetallePedido


def test_tabla_existe(test_engine):
    inspector = inspect(test_engine)
    assert "detalle_pedido" in inspector.get_table_names()


def test_columnas_requeridas(test_engine):
    inspector = inspect(test_engine)
    cols = {c["name"] for c in inspector.get_columns("detalle_pedido")}
    assert {"id", "pedido_id", "producto_id", "cantidad", "precio_unitario", "subtotal"} <= cols


def test_instanciar_detalle_pedido():
    detalle = DetallePedido(
        pedido_id=1,
        producto_id=2,
        cantidad=3,
        precio_unitario=10.0,
        subtotal=30.0,
    )
    assert detalle.pedido_id == 1
    assert detalle.producto_id == 2
    assert detalle.cantidad == 3
    assert detalle.precio_unitario == 10.0
    assert detalle.subtotal == 30.0


def test_pk_es_id():
    mapper = DetallePedido.__mapper__
    pk_cols = [c.name for c in mapper.primary_key]
    assert pk_cols == ["id"]


def test_tablename():
    assert DetallePedido.__tablename__ == "detalle_pedido"
