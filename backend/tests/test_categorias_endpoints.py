from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_get_categorias_vacio(patch_uow_session):
    response = client.get("/categorias")
    assert response.status_code == 200
    assert response.json() == []


def test_post_categorias_crea(patch_uow_session):
    response = client.post("/categorias", json={"nombre": "Bebidas"})
    assert response.status_code == 201
    data = response.json()
    assert data["nombre"] == "Bebidas"
    assert data["id"] is not None
    assert data["descripcion"] is None


def test_get_categoria_no_existente_404(patch_uow_session):
    response = client.get("/categorias/9999")
    assert response.status_code == 404


def test_put_categoria(patch_uow_session):
    created = client.post("/categorias", json={"nombre": "Bebidas", "descripcion": "Original"})
    cat_id = created.json()["id"]
    response = client.put(f"/categorias/{cat_id}", json={"nombre": "Aguas"})
    assert response.status_code == 200
    data = response.json()
    assert data["nombre"] == "Aguas"
    assert data["descripcion"] == "Original"


def test_delete_categoria(patch_uow_session):
    created = client.post("/categorias", json={"nombre": "Para borrar"})
    cat_id = created.json()["id"]
    delete_resp = client.delete(f"/categorias/{cat_id}")
    assert delete_resp.status_code == 200
    assert delete_resp.json() == {"ok": True}
    get_resp = client.get(f"/categorias/{cat_id}")
    assert get_resp.status_code == 404


def test_post_duplicado_409(patch_uow_session):
    client.post("/categorias", json={"nombre": "Bebidas"})
    response = client.post("/categorias", json={"nombre": "Bebidas"})
    assert response.status_code == 409


def test_get_categorias_lista_varios(patch_uow_session):
    client.post("/categorias", json={"nombre": "Bebidas"})
    client.post("/categorias", json={"nombre": "Postres"})
    response = client.get("/categorias")
    assert response.status_code == 200
    nombres = {c["nombre"] for c in response.json()}
    assert nombres == {"Bebidas", "Postres"}
