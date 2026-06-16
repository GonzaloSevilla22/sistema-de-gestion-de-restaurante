from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_get_ingredientes_vacio(patch_uow_session):
    response = client.get("/ingredientes")
    assert response.status_code == 200
    assert response.json() == []


def test_post_ingredientes_crea(patch_uow_session):
    response = client.post("/ingredientes", json={"nombre": "Harina", "unidad": "kg", "stock": 50.0})
    assert response.status_code == 201
    data = response.json()
    assert data["nombre"] == "Harina"
    assert data["unidad"] == "kg"
    assert data["stock"] == 50.0
    assert data["id"] is not None


def test_post_ingrediente_sin_stock(patch_uow_session):
    response = client.post("/ingredientes", json={"nombre": "Sal", "unidad": "gr"})
    assert response.status_code == 201
    assert response.json()["stock"] is None


def test_get_ingrediente_no_existente_404(patch_uow_session):
    response = client.get("/ingredientes/9999")
    assert response.status_code == 404


def test_put_ingrediente(patch_uow_session):
    created = client.post("/ingredientes", json={"nombre": "Tomate", "unidad": "kg", "stock": 20.0})
    ing_id = created.json()["id"]
    response = client.put(f"/ingredientes/{ing_id}", json={"stock": 15.0})
    assert response.status_code == 200
    data = response.json()
    assert data["nombre"] == "Tomate"
    assert data["stock"] == 15.0


def test_delete_ingrediente(patch_uow_session):
    created = client.post("/ingredientes", json={"nombre": "Para borrar", "unidad": "gr"})
    ing_id = created.json()["id"]
    delete_resp = client.delete(f"/ingredientes/{ing_id}")
    assert delete_resp.status_code == 200
    assert delete_resp.json() == {"ok": True}
    get_resp = client.get(f"/ingredientes/{ing_id}")
    assert get_resp.status_code == 404


def test_get_ingredientes_lista_varios(patch_uow_session):
    client.post("/ingredientes", json={"nombre": "Harina", "unidad": "kg"})
    client.post("/ingredientes", json={"nombre": "Tomate", "unidad": "kg"})
    response = client.get("/ingredientes")
    assert response.status_code == 200
    nombres = {i["nombre"] for i in response.json()}
    assert nombres == {"Harina", "Tomate"}
