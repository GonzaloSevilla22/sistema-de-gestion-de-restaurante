# Tasks: C-04 — backend-ingredientes

## Checklist de implementación

- [x] 1. Crear `app/modules/ingredientes/__init__.py`
- [x] 2. Crear `app/modules/ingredientes/models.py` — modelo `Ingrediente` (id, nombre, unidad, stock nullable)
- [x] 3. Crear `app/modules/ingredientes/schemas.py` — `IngredienteCreate`, `IngredienteUpdate`, `IngredienteResponse`
- [x] 4. Crear `app/modules/ingredientes/repository.py` — `IngredienteRepository(BaseRepository[Ingrediente])`
- [x] 5. Crear `app/modules/ingredientes/unit_of_work.py` — `IngredienteUoW(BaseUoW)`
- [x] 6. Crear `app/modules/ingredientes/service.py` — CRUD completo
- [x] 7. Crear `app/modules/ingredientes/router.py` — 5 endpoints bajo `/ingredientes`
- [x] 8. Registrar `ingredientes_router` en `main.py`
- [x] 9. Actualizar `seed.py` — remover graceful fallback, seed real de Harina/Tomate/Queso
- [x] 10. Tests TDD — `test_ingredientes_model.py` (9 tests: model × 2, schemas × 7)
- [x] 11. Tests TDD — `test_ingredientes_uow.py` (3 tests)
- [x] 12. Tests TDD — `test_ingredientes_service.py` (9 tests: CRUD + edge cases)
- [x] 13. Tests TDD — `test_ingredientes_endpoints.py` (7 tests: HTTP layer)

## Resultado

- 28 tests nuevos, todos GREEN
- Suite total al completar: 66/66 tests GREEN
