## 1. Modelo SQLAlchemy (TDD — safety net primero)

- [x] 1.1 Crear `backend/app/modules/categorias/__init__.py` (vacío)
- [x] 1.2 **RED**: Escribir `tests/test_categorias_model.py` → test `test_tabla_categorias_creada` verifica que `Base.metadata.tables` contiene `"categorias"` después de importar el modelo
- [x] 1.3 Crear `backend/app/modules/categorias/models.py` con `class Categoria(Base)`: columnas `id` (PK, autoincrement), `nombre` (String, not null, unique), `descripcion` (String, nullable)
- [x] 1.4 **GREEN**: Confirmar que `test_tabla_categorias_creada` pasa
- [x] 1.5 **TRIANGULATE**: Agregar `test_nombre_unique_constraint` → insertar dos categorías con el mismo nombre lanza `IntegrityError`

## 2. Schemas Pydantic

- [x] 2.1 Crear `backend/app/modules/categorias/schemas.py` con `CategoriaCreate`, `CategoriaUpdate`, `CategoriaResponse`
- [x] 2.2 **RED**: Agregar a `tests/test_categorias_model.py` → `test_create_schema_forbids_extra`, `test_create_schema_requires_nombre`, `test_response_schema_from_orm`
- [x] 2.3 **GREEN**: Confirmar que los tests de schema pasan (8/8)

## 3. Repository y Unit of Work

- [x] 3.1 Crear `backend/app/modules/categorias/repository.py` con `class CategoriaRepository(BaseRepository[Categoria])`
- [x] 3.2 Crear `backend/app/modules/categorias/unit_of_work.py` con `class CategoriaUoW(BaseUoW)` exponiendo `self.categorias`
- [x] 3.3 **RED**: Escribir `tests/test_categorias_uow.py` → `test_uow_expone_categorias_repository`
- [x] 3.4 **GREEN + TRIANGULATE**: 3/3 tests GREEN (`expone_repo`, `add_and_persist`, `get_all_empty`)

## 4. Service

- [x] 4.1 Crear `backend/app/modules/categorias/service.py` con `CategoriaService(uow_factory)`
- [x] 4.2 **RED**: Escribir `tests/test_categorias_service.py` → 2 tests iniciales
- [x] 4.3 **GREEN**: Dos tests pasan
- [x] 4.4 **TRIANGULATE**: 9/9 tests GREEN (crear, 409, obtener, actualizar_parcial, eliminar, 404s)
- [x] 4.5 **REFACTOR**: Sin duplicación — no se necesitó extraer helper

## 5. Router

- [x] 5.1 Crear `backend/app/modules/categorias/router.py` con 5 endpoints REST
- [x] 5.2 Registrar en `backend/main.py`: `app.include_router(categorias_router)`
- [x] 5.3 **RED**: Escribir `tests/test_categorias_endpoints.py` → 2 tests iniciales
- [x] 5.4 **GREEN**: Dos tests de endpoint pasan (fix: StaticPool en conftest para cross-thread SQLite)
- [x] 5.5 **TRIANGULATE**: 7/7 tests GREEN (404, PUT parcial, DELETE, 409, lista múltiple)
- [x] 5.6 **REFACTOR**: Sin duplicación entre test files de categorias

## 6. Verificación manual y seed

- [ ] 6.1 Arrancar servidor y verificar docs en `http://localhost:8000/docs`
- [x] 6.2 `python seed.py` ejecutado dos veces — idempotente, 3 categorías insertadas (ingredientes skipped gracefully hasta C-04)
- [x] 6.3 Suite completa: 38/38 tests GREEN
