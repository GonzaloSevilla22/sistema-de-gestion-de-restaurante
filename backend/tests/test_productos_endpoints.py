from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def _crear_categoria(nombre: str = "Bebidas") -> int:
    resp = client.post("/categorias", json={"nombre": nombre})
    return resp.json()["id"]


def test_get_productos_vacio(patch_uow_session):
    response = client.get("/productos")
    assert response.status_code == 200
    assert response.json() == []


def test_post_productos_crea(patch_uow_session):
    cat_id = _crear_categoria()
    response = client.post(
        "/productos",
        json={"nombre": "Agua", "precio": 1.5, "categoria_id": cat_id},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["nombre"] == "Agua"
    assert data["precio"] == 1.5
    assert data["categoria_id"] == cat_id
    assert data["id"] is not None
    assert data["descripcion"] is None


def test_post_producto_categoria_inexistente_404(patch_uow_session):
    response = client.post(
        "/productos",
        json={"nombre": "Agua", "precio": 1.5, "categoria_id": 9999},
    )
    assert response.status_code == 404


def test_get_producto_no_existente_404(patch_uow_session):
    response = client.get("/productos/9999")
    assert response.status_code == 404


def test_put_producto(patch_uow_session):
    cat_id = _crear_categoria()
    created = client.post(
        "/productos",
        json={"nombre": "Agua", "precio": 1.5, "categoria_id": cat_id},
    )
    prod_id = created.json()["id"]
    response = client.put(f"/productos/{prod_id}", json={"precio": 2.0})
    assert response.status_code == 200
    data = response.json()
    assert data["nombre"] == "Agua"
    assert data["precio"] == 2.0


def test_delete_producto(patch_uow_session):
    cat_id = _crear_categoria()
    created = client.post(
        "/productos",
        json={"nombre": "Para borrar", "precio": 5.0, "categoria_id": cat_id},
    )
    prod_id = created.json()["id"]
    delete_resp = client.delete(f"/productos/{prod_id}")
    assert delete_resp.status_code == 200
    assert delete_resp.json() == {"ok": True}
    get_resp = client.get(f"/productos/{prod_id}")
    assert get_resp.status_code == 404


def test_get_productos_lista_varios(patch_uow_session):
    cat_id = _crear_categoria()
    client.post("/productos", json={"nombre": "Agua", "precio": 1.5, "categoria_id": cat_id})
    client.post("/productos", json={"nombre": "Pizza", "precio": 12.0, "categoria_id": cat_id})
    response = client.get("/productos")
    assert response.status_code == 200
    nombres = {p["nombre"] for p in response.json()}
    assert nombres == {"Agua", "Pizza"}
