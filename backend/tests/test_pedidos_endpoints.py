from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_get_pedidos_vacio(patch_uow_session):
    response = client.get("/pedidos")
    assert response.status_code == 200
    assert response.json() == []


def test_post_pedido_crea(patch_uow_session):
    response = client.post("/pedidos", json={"estado": "pendiente", "total": 0.0})
    assert response.status_code == 201
    data = response.json()
    assert data["estado"] == "pendiente"
    assert data["total"] == 0.0
    assert data["id"] is not None
    assert data["fecha"] is not None


def test_post_pedido_total_default(patch_uow_session):
    response = client.post("/pedidos", json={"estado": "pendiente"})
    assert response.status_code == 201
    assert response.json()["total"] == 0.0


def test_post_pedido_estado_invalido_422(patch_uow_session):
    response = client.post("/pedidos", json={"estado": "desconocido", "total": 0.0})
    assert response.status_code == 422


def test_post_pedido_sin_estado_422(patch_uow_session):
    response = client.post("/pedidos", json={"total": 0.0})
    assert response.status_code == 422


def test_get_pedido_existente(patch_uow_session):
    created = client.post("/pedidos", json={"estado": "pendiente", "total": 50.0})
    pedido_id = created.json()["id"]
    response = client.get(f"/pedidos/{pedido_id}")
    assert response.status_code == 200
    assert response.json()["total"] == 50.0


def test_get_pedido_no_existente_404(patch_uow_session):
    response = client.get("/pedidos/9999")
    assert response.status_code == 404


def test_put_pedido_actualiza_estado(patch_uow_session):
    created = client.post("/pedidos", json={"estado": "pendiente", "total": 0.0})
    pedido_id = created.json()["id"]
    response = client.put(f"/pedidos/{pedido_id}", json={"estado": "confirmado"})
    assert response.status_code == 200
    assert response.json()["estado"] == "confirmado"
    assert response.json()["total"] == 0.0


def test_put_pedido_actualiza_total(patch_uow_session):
    created = client.post("/pedidos", json={"estado": "pendiente", "total": 0.0})
    pedido_id = created.json()["id"]
    response = client.put(f"/pedidos/{pedido_id}", json={"total": 300.0})
    assert response.status_code == 200
    assert response.json()["total"] == 300.0
    assert response.json()["estado"] == "pendiente"


def test_put_pedido_estado_invalido_422(patch_uow_session):
    created = client.post("/pedidos", json={"estado": "pendiente", "total": 0.0})
    pedido_id = created.json()["id"]
    response = client.put(f"/pedidos/{pedido_id}", json={"estado": "archivado"})
    assert response.status_code == 422


def test_put_pedido_no_existente_404(patch_uow_session):
    response = client.put("/pedidos/9999", json={"estado": "confirmado"})
    assert response.status_code == 404


def test_delete_pedido(patch_uow_session):
    created = client.post("/pedidos", json={"estado": "pendiente", "total": 0.0})
    pedido_id = created.json()["id"]
    delete_resp = client.delete(f"/pedidos/{pedido_id}")
    assert delete_resp.status_code == 200
    assert delete_resp.json() == {"ok": True}
    get_resp = client.get(f"/pedidos/{pedido_id}")
    assert get_resp.status_code == 404


def test_delete_pedido_no_existente_404(patch_uow_session):
    response = client.delete("/pedidos/9999")
    assert response.status_code == 404


def test_get_pedidos_lista_varios(patch_uow_session):
    client.post("/pedidos", json={"estado": "pendiente", "total": 10.0})
    client.post("/pedidos", json={"estado": "confirmado", "total": 20.0})
    response = client.get("/pedidos")
    assert response.status_code == 200
    assert len(response.json()) == 2
