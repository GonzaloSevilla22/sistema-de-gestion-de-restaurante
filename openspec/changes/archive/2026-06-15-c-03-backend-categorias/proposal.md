## Why

Con la infraestructura de C-02 disponible (BaseRepository, BaseUoW, engine SQLAlchemy), el primer módulo de negocio a construir es Categorías: es la entidad raíz del catálogo y los módulos C-05 (Productos) y C-07 (Pedidos) dependen de que exista antes de poder implementarse.

## What Changes

- `backend/app/modules/categorias/models.py` — modelo SQLAlchemy `Categoria` con campos `id`, `nombre`, `descripcion`; registrado en `Base` y tabla creada con `Base.metadata.create_all()`
- `backend/app/modules/categorias/schemas.py` — `CategoriaCreate`, `CategoriaUpdate`, `CategoriaResponse` con Pydantic v2 (`extra='forbid'` en Create/Update)
- `backend/app/modules/categorias/repository.py` — `CategoriaRepository(BaseRepository[Categoria])`
- `backend/app/modules/categorias/unit_of_work.py` — `CategoriaUoW(BaseUoW)` exponiendo `self.categorias: CategoriaRepository`
- `backend/app/modules/categorias/service.py` — `CategoriaService` con `listar()`, `obtener(id)`, `crear(data)`, `actualizar(id, data)`, `eliminar(id)`
- `backend/app/modules/categorias/router.py` — 5 endpoints REST: `GET /categorias`, `GET /categorias/{id}`, `POST /categorias`, `PUT /categorias/{id}`, `DELETE /categorias/{id}`
- `backend/main.py` — registrar el router de categorías con `app.include_router()`
- `backend/tests/test_categorias.py` — suite TDD: tests de endpoint via `TestClient` + tests de `CategoriaService` + verificación de idempotencia

## Capabilities

### New Capabilities

- `categorias-crud`: API REST completa para la entidad Categoría — modelo, schemas, repositorio, UoW, servicio y 5 endpoints CRUD

### Modified Capabilities

- `backend-foundation`: El `main.py` incluye el router de categorías — es un cambio de implementación, no de requisito. No requiere delta spec.

## Impact

- **Depende de**: C-02 (`BaseRepository`, `BaseUoW`, `engine`, `Base`)
- **Desbloquea**: C-05 (`backend-productos` necesita FK `categoria_id`), C-07 (`backend-pedidos` según grafo), C-10 (`frontend-categorias`)
- **APIs nuevas**: `GET /categorias`, `GET /categorias/{id}`, `POST /categorias`, `PUT /categorias/{id}`, `DELETE /categorias/{id}`
- **DB**: nueva tabla `categorias` en `app.db`
- **Sin breaking changes** sobre el contrato existente de `/health`
