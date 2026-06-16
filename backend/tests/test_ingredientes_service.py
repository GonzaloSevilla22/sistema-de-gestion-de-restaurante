import pytest
from fastapi import HTTPException

from app.modules.ingredientes.schemas import IngredienteCreate, IngredienteUpdate
from app.modules.ingredientes.service import IngredienteService


def test_listar_retorna_lista_vacia(patch_uow_session):
    service = IngredienteService()
    assert service.listar() == []


def test_obtener_no_existente_lanza_404(patch_uow_session):
    service = IngredienteService()
    with pytest.raises(HTTPException) as exc:
        service.obtener(9999)
    assert exc.value.status_code == 404


def test_crear_ingrediente(patch_uow_session):
    service = IngredienteService()
    ing = service.crear(IngredienteCreate(nombre="Harina", unidad="kg", stock=50.0))
    assert ing.id is not None
    assert ing.nombre == "Harina"
    assert ing.unidad == "kg"
    assert ing.stock == 50.0


def test_crear_ingrediente_sin_stock(patch_uow_session):
    service = IngredienteService()
    ing = service.crear(IngredienteCreate(nombre="Sal", unidad="gr"))
    assert ing.id is not None
    assert ing.stock is None


def test_obtener_ingrediente_existente(patch_uow_session):
    service = IngredienteService()
    created = service.crear(IngredienteCreate(nombre="Tomate", unidad="kg", stock=20.0))
    found = service.obtener(created.id)
    assert found.nombre == "Tomate"


def test_actualizar_parcial(patch_uow_session):
    service = IngredienteService()
    ing = service.crear(IngredienteCreate(nombre="Harina", unidad="kg", stock=50.0))
    updated = service.actualizar(ing.id, IngredienteUpdate(stock=30.0))
    assert updated.nombre == "Harina"
    assert updated.unidad == "kg"
    assert updated.stock == 30.0


def test_actualizar_no_existente_lanza_404(patch_uow_session):
    service = IngredienteService()
    with pytest.raises(HTTPException) as exc:
        service.actualizar(9999, IngredienteUpdate(nombre="X"))
    assert exc.value.status_code == 404


def test_eliminar_ingrediente(patch_uow_session):
    service = IngredienteService()
    ing = service.crear(IngredienteCreate(nombre="Para eliminar", unidad="gr"))
    result = service.eliminar(ing.id)
    assert result is True
    with pytest.raises(HTTPException) as exc:
        service.obtener(ing.id)
    assert exc.value.status_code == 404


def test_eliminar_lanza_404_si_no_existe(patch_uow_session):
    service = IngredienteService()
    with pytest.raises(HTTPException) as exc:
        service.eliminar(9999)
    assert exc.value.status_code == 404
