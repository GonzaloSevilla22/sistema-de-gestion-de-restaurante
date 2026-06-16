## 1. Verificar infraestructura existente (C-01 ya implementó)

- [x] 1.1 Confirmar que `app/core/config.py` expone `settings` con `DATABASE_URL` leyendo desde `.env`
- [x] 1.2 Confirmar que `app/core/database.py` expone `engine`, `SessionLocal`, `Base`, `get_db()`
- [x] 1.3 Confirmar que `app/core/repository.py` define `BaseRepository[T]` con `get_all`, `get_by_id`, `add`, `update`, `delete`
- [x] 1.4 Confirmar que `app/core/unit_of_work.py` define `BaseUoW` con `__enter__`/`__exit__` y commit/rollback
- [x] 1.5 Confirmar que `main.py` configura CORS con `allow_origins=["http://localhost:5173"]`
- [x] 1.6 Confirmar que `app/modules/health/router.py` expone `GET /health` → `{"status": "ok"}`

## 2. Completar dependencias de testing

- [x] 2.1 Agregar `pytest`, `httpx` a `requirements.txt` e instalar en `.venv` (`pip install pytest httpx`)
- [x] 2.2 Crear `backend/tests/__init__.py` y `backend/tests/conftest.py` con fixture de DB de test en memoria (`sqlite:///:memory:`)

## 3. Tests de BaseRepository[T] (TDD)

- [x] 3.1 **RED**: Escribir `tests/test_repository.py` con test `test_get_all_empty` → lista vacía al inicio
- [x] 3.2 **GREEN**: Confirmar que `BaseRepository.get_all()` pasa el test con el modelo de test
- [x] 3.3 **TRIANGULATE**: Agregar tests `test_add_and_get_by_id`, `test_delete_existing`, `test_delete_nonexistent_returns_false`
- [x] 3.4 **REFACTOR**: Limpiar fixtures y helpers si hay duplicación (renombrar TestItem → SampleItem para evitar warning de pytest)

## 4. Tests de BaseUoW (TDD)

- [x] 4.1 **RED**: Escribir `tests/test_unit_of_work.py` con test `test_commit_on_clean_exit` → entidad persiste tras el bloque `with`
- [x] 4.2 **GREEN**: Confirmar que `BaseUoW` pasa el test de commit automático
- [x] 4.3 **TRIANGULATE**: Agregar test `test_rollback_on_exception` → excepción dentro del bloque `with` revierte cambios
- [x] 4.4 **REFACTOR**: Reemplazar test de `is_active` (no confiable en SQLAlchemy 2.x) por test de sesiones independientes

## 5. Test del endpoint /health (TDD)

- [x] 5.1 **RED**: Escribir `tests/test_health.py` con `TestClient` de FastAPI → `GET /health` retorna 200 y `{"status": "ok"}`
- [x] 5.2 **GREEN**: Confirmar que el test pasa contra `main.app`
- [x] 5.3 Ejecutar toda la suite: `pytest backend/tests/ -v` — todos los tests deben ser GREEN (11/11)

## 6. Crear seed.py

- [x] 6.1 Crear `backend/seed.py` con deferred imports para modelos (funciona una vez C-03/C-04 implementen sus modelos)
- [x] 6.2 Implementar lógica idempotente: `session.query(Model).filter_by(nombre=x).first()` antes de insertar
- [x] 6.3 Seed data: 3 categorías (Bebidas, Platos principales, Postres) + 3 ingredientes (Harina/kg/50, Tomate/kg/20, Queso/kg/10)
- [ ] 6.4 Verificar: `python seed.py` dos veces seguidas no genera duplicados ni errores (pendiente hasta C-03/C-04)

## 7. Verificación manual final

- [x] 7.1 Arrancar servidor: `python -m fastapi dev main.py` desde `backend/`
- [x] 7.2 Verificar `GET http://localhost:8000/health` → HTTP 200 `{"status": "ok"}` (confirmado via curl)
- [ ] 7.3 Verificar docs disponibles en `http://localhost:8000/docs` (verificar manualmente en browser)
