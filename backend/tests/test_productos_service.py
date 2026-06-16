import pytest
from fastapi import HTTPException

from app.modules.categorias.schemas import CategoriaCreate
from app.modules.categorias.service import CategoriaService
from app.modules.productos.schemas import ProductoCreate, ProductoUpdate
from app.modules.productos.service import ProductoService


def _crear_categoria(nombre: str = "Bebidas") -> int:
    svc = CategoriaService()
    cat = svc.crear(CategoriaCreate(nombre=nombre))
    return cat.id


def test_listar_retorna_lista_vacia(patch_uow_session):
    service = ProductoService()
    assert service.listar() == []


def test_obtener_no_existente_lanza_404(patch_uow_session):
    service = ProductoService()
    with pytest.raises(HTTPException) as exc:
        service.obtener(9999)
    assert exc.value.status_code == 404


def test_crear_producto(patch_uow_session):
    cat_id = _crear_categoria()
    service = ProductoService()
    prod = service.crear(ProductoCreate(nombre="Agua", precio=1.5, categoria_id=cat_id))
    assert prod.id is not None
    assert prod.nombre == "Agua"
    assert prod.precio == 1.5
    assert prod.categoria_id == cat_id


def test_crear_producto_descripcion_opcional(patch_uow_session):
    cat_id = _crear_categoria("Postres")
    service = ProductoService()
    prod = service.crear(ProductoCreate(nombre="Helado", precio=5.0, categoria_id=cat_id))
    assert prod.descripcion is None


def test_crear_producto_categoria_inexistente_lanza_404(patch_uow_session):
    service = ProductoService()
    with pytest.raises(HTTPException) as exc:
        service.crear(ProductoCreate(nombre="Agua", precio=1.5, categoria_id=9999))
    assert exc.value.status_code == 404


def test_obtener_producto_existente(patch_uow_session):
    cat_id = _crear_categoria()
    service = ProductoService()
    created = service.crear(ProductoCreate(nombre="Pizza", precio=12.0, categoria_id=cat_id))
    found = service.obtener(created.id)
    assert found.nombre == "Pizza"


def test_actualizar_parcial(patch_uow_session):
    cat_id = _crear_categoria()
    service = ProductoService()
    prod = service.crear(ProductoCreate(nombre="Agua", precio=1.5, categoria_id=cat_id))
    updated = service.actualizar(prod.id, ProductoUpdate(precio=2.0))
    assert updated.nombre == "Agua"
    assert updated.precio == 2.0
    assert updated.categoria_id == cat_id


def test_actualizar_no_existente_lanza_404(patch_uow_session):
    service = ProductoService()
    with pytest.raises(HTTPException) as exc:
        service.actualizar(9999, ProductoUpdate(nombre="X"))
    assert exc.value.status_code == 404


def test_actualizar_categoria_inexistente_lanza_404(patch_uow_session):
    cat_id = _crear_categoria()
    service = ProductoService()
    prod = service.crear(ProductoCreate(nombre="Agua", precio=1.5, categoria_id=cat_id))
    with pytest.raises(HTTPException) as exc:
        service.actualizar(prod.id, ProductoUpdate(categoria_id=9999))
    assert exc.value.status_code == 404


def test_eliminar_producto(patch_uow_session):
    cat_id = _crear_categoria()
    service = ProductoService()
    prod = service.crear(ProductoCreate(nombre="Para eliminar", precio=1.0, categoria_id=cat_id))
    result = service.eliminar(prod.id)
    assert result is True
    with pytest.raises(HTTPException) as exc:
        service.obtener(prod.id)
    assert exc.value.status_code == 404


def test_eliminar_lanza_404_si_no_existe(patch_uow_session):
    service = ProductoService()
    with pytest.raises(HTTPException) as exc:
        service.eliminar(9999)
    assert exc.value.status_code == 404
