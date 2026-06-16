# Tasks: C-05 — backend-productos

## Checklist de implementación

- [x] 1. Crear `app/modules/productos/__init__.py`
- [x] 2. Crear `app/modules/productos/models.py` — modelo `Producto` con FK `categoria_id → categorias.id`
- [x] 3. Crear `app/modules/productos/schemas.py` — `ProductoCreate`, `ProductoUpdate`, `ProductoResponse`
- [x] 4. Crear `app/modules/productos/repository.py` — `ProductoRepository(BaseRepository[Producto])`
- [x] 5. Crear `app/modules/productos/unit_of_work.py` — `ProductoUoW` con `self.productos` y `self.categorias` en la misma sesión
- [x] 6. Crear `app/modules/productos/service.py` — CRUD con validación FK explícita (404 si categoría no existe en crear/actualizar)
- [x] 7. Crear `app/modules/productos/router.py` — 5 endpoints bajo `/productos`
- [x] 8. Registrar `productos_router` en `main.py`
- [x] 9. Actualizar `seed.py` — agregar `_seed_productos()` con 4 productos; usar `session.flush()` antes para tener IDs de categoría disponibles
- [x] 10. Tests TDD — `test_productos_model.py` (9 tests: model × 2, schemas × 7)
- [x] 11. Tests TDD — `test_productos_service.py` (10 tests: CRUD + validación FK + edge cases)
- [x] 12. Tests TDD — `test_productos_endpoints.py` (8 tests: HTTP layer incluyendo 404 por categoría inválida)

## Resultado

- 27 tests nuevos, todos GREEN
- Suite total al completar: 93/93 tests GREEN
