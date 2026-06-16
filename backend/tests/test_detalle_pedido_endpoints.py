import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


@pytest.fixture
def pedido_y_producto(patch_uow_session):
    cat = client.post("/categorias", json={"nombre": "CatTest", "descripcion": None})
    prod = client.post(
        "/productos",
        json={"nombre": "ProdTest", "descripcion": None, "precio": 10.0, "categoria_id": cat.json()["id"]},
    )
    ped = client.post("/pedidos", json={"estado": "pendiente", "total": 0.0})
    return ped.json()["id"], prod.json()["id"]


def test_get_detalle_pedido_lista_vacia(patch_uow_session):
    response = client.get("/detalle-pedido")
    assert response.status_code == 200
    assert response.json() == []


def test_post_detalle_pedido_crea_201(pedido_y_producto):
    ped_id, prod_id = pedido_y_producto
    response = client.post(
        "/detalle-pedido",
        json={"pedido_id": ped_id, "producto_id": prod_id, "cantidad": 2, "precio_unitario": 10.0},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["id"] is not None
    assert data["subtotal"] == 20.0
    assert data["pedido_id"] == ped_id
    assert data["producto_id"] == prod_id


def test_post_subtotal_calculado(pedido_y_producto):
    ped_id, prod_id = pedido_y_producto
    response = client.post(
        "/detalle-pedido",
        json={"pedido_id": ped_id, "producto_id": prod_id, "cantidad": 5, "precio_unitario": 3.0},
    )
    assert response.status_code == 201
    assert response.json()["subtotal"] == 15.0


def test_post_pedido_inexistente_404(patch_uow_session):
    response = client.post(
        "/detalle-pedido",
        json={"pedido_id": 9999, "producto_id": 1, "cantidad": 1, "precio_unitario": 1.0},
    )
    assert response.status_code == 404


def test_post_producto_inexistente_404(pedido_y_producto):
    ped_id, _ = pedido_y_producto
    response = client.post(
        "/detalle-pedido",
        json={"pedido_id": ped_id, "producto_id": 9999, "cantidad": 1, "precio_unitario": 1.0},
    )
    assert response.status_code == 404


def test_post_campos_extra_422(pedido_y_producto):
    ped_id, prod_id = pedido_y_producto
    response = client.post(
        "/detalle-pedido",
        json={"pedido_id": ped_id, "producto_id": prod_id, "cantidad": 1, "precio_unitario": 1.0, "subtotal": 99.0},
    )
    assert response.status_code == 422


def test_get_detalle_por_id(pedido_y_producto):
    ped_id, prod_id = pedido_y_producto
    created = client.post(
        "/detalle-pedido",
        json={"pedido_id": ped_id, "producto_id": prod_id, "cantidad": 1, "precio_unitario": 20.0},
    )
    detalle_id = created.json()["id"]
    response = client.get(f"/detalle-pedido/{detalle_id}")
    assert response.status_code == 200
    assert response.json()["subtotal"] == 20.0


def test_get_detalle_no_existente_404(patch_uow_session):
    response = client.get("/detalle-pedido/9999")
    assert response.status_code == 404


def test_put_actualiza_cantidad_y_subtotal(pedido_y_producto):
    ped_id, prod_id = pedido_y_producto
    created = client.post(
        "/detalle-pedido",
        json={"pedido_id": ped_id, "producto_id": prod_id, "cantidad": 2, "precio_unitario": 5.0},
    )
    detalle_id = created.json()["id"]
    response = client.put(f"/detalle-pedido/{detalle_id}", json={"cantidad": 4})
    assert response.status_code == 200
    assert response.json()["subtotal"] == 20.0


def test_put_no_existente_404(patch_uow_session):
    response = client.put("/detalle-pedido/9999", json={"cantidad": 1})
    assert response.status_code == 404


def test_delete_detalle(pedido_y_producto):
    ped_id, prod_id = pedido_y_producto
    created = client.post(
        "/detalle-pedido",
        json={"pedido_id": ped_id, "producto_id": prod_id, "cantidad": 1, "precio_unitario": 10.0},
    )
    detalle_id = created.json()["id"]
    delete_resp = client.delete(f"/detalle-pedido/{detalle_id}")
    assert delete_resp.status_code == 204
    get_resp = client.get(f"/detalle-pedido/{detalle_id}")
    assert get_resp.status_code == 404


def test_delete_no_existente_404(patch_uow_session):
    response = client.delete("/detalle-pedido/9999")
    assert response.status_code == 404


def test_get_lista_varios(pedido_y_producto):
    ped_id, prod_id = pedido_y_producto
    client.post("/detalle-pedido", json={"pedido_id": ped_id, "producto_id": prod_id, "cantidad": 1, "precio_unitario": 10.0})
    client.post("/detalle-pedido", json={"pedido_id": ped_id, "producto_id": prod_id, "cantidad": 2, "precio_unitario": 5.0})
    response = client.get("/detalle-pedido")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_pedido_incluye_detalles(pedido_y_producto):
    ped_id, prod_id = pedido_y_producto
    client.post("/detalle-pedido", json={"pedido_id": ped_id, "producto_id": prod_id, "cantidad": 3, "precio_unitario": 10.0})
    response = client.get(f"/pedidos/{ped_id}")
    assert response.status_code == 200
    data = response.json()
    assert "detalles" in data
    assert len(data["detalles"]) == 1
    assert data["detalles"][0]["subtotal"] == 30.0
