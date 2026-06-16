import pytest
from fastapi import HTTPException

from app.modules.categorias.schemas import CategoriaCreate, CategoriaUpdate
from app.modules.categorias.service import CategoriaService


def test_listar_retorna_lista_vacia(patch_uow_session):
    service = CategoriaService()
    assert service.listar() == []


def test_obtener_no_existente_lanza_404(patch_uow_session):
    service = CategoriaService()
    with pytest.raises(HTTPException) as exc:
        service.obtener(9999)
    assert exc.value.status_code == 404


def test_crear_categoria(patch_uow_session):
    service = CategoriaService()
    cat = service.crear(CategoriaCreate(nombre="Bebidas", descripcion="Frías y calientes"))
    assert cat.id is not None
    assert cat.nombre == "Bebidas"
    assert cat.descripcion == "Frías y calientes"


def test_crear_duplicado_lanza_409(patch_uow_session):
    service = CategoriaService()
    service.crear(CategoriaCreate(nombre="Bebidas"))
    with pytest.raises(HTTPException) as exc:
        service.crear(CategoriaCreate(nombre="Bebidas"))
    assert exc.value.status_code == 409


def test_obtener_categoria_existente(patch_uow_session):
    service = CategoriaService()
    created = service.crear(CategoriaCreate(nombre="Postres"))
    found = service.obtener(created.id)
    assert found.nombre == "Postres"


def test_actualizar_parcial(patch_uow_session):
    service = CategoriaService()
    cat = service.crear(CategoriaCreate(nombre="Bebidas", descripcion="Original"))
    updated = service.actualizar(cat.id, CategoriaUpdate(nombre="Aguas"))
    assert updated.nombre == "Aguas"
    assert updated.descripcion == "Original"


def test_actualizar_no_existente_lanza_404(patch_uow_session):
    service = CategoriaService()
    with pytest.raises(HTTPException) as exc:
        service.actualizar(9999, CategoriaUpdate(nombre="X"))
    assert exc.value.status_code == 404


def test_eliminar_categoria(patch_uow_session):
    service = CategoriaService()
    cat = service.crear(CategoriaCreate(nombre="Para eliminar"))
    result = service.eliminar(cat.id)
    assert result is True
    with pytest.raises(HTTPException) as exc:
        service.obtener(cat.id)
    assert exc.value.status_code == 404


def test_eliminar_lanza_404_si_no_existe(patch_uow_session):
    service = CategoriaService()
    with pytest.raises(HTTPException) as exc:
        service.eliminar(9999)
    assert exc.value.status_code == 404
