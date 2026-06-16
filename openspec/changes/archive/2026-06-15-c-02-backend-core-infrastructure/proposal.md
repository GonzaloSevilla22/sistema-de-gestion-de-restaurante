## Why

El backend necesita una capa de infraestructura compartida antes de que cualquier módulo de negocio (categorías, productos, ingredientes, pedidos) pueda implementarse. Esta capa provee la configuración de la app FastAPI, el acceso a la base de datos SQLite vía SQLAlchemy y los patrones Repository/UoW que todos los módulos reutilizarán.

## What Changes

- `backend/app/core/config.py` — `Settings` con `pydantic-settings` leyendo `DATABASE_URL` desde `.env`
- `backend/app/core/database.py` — `engine`, `SessionLocal`, `Base` (SQLAlchemy declarativa), `get_db()` como dependency FastAPI
- `backend/app/core/repository.py` — `BaseRepository[T]` genérico con `get_all()`, `get_by_id()`, `add()`, `update()`, `delete()`
- `backend/app/core/unit_of_work.py` — `BaseUoW` con context manager (`__enter__`/`__exit__`), commit/rollback automático
- `backend/main.py` — instancia `FastAPI`, CORS habilitado para `http://localhost:5173`, router `/health` incluido
- `backend/app/modules/health/router.py` — `GET /health` retorna `{"status": "ok"}`
- `backend/seed.py` — script de datos iniciales (categorías e ingredientes de ejemplo)

## Capabilities

### New Capabilities

- `backend-foundation`: Configuración FastAPI con CORS, Settings vía pydantic-settings, health check endpoint `/health`
- `data-access-layer`: SQLAlchemy engine + SessionLocal + Base declarativa + BaseRepository[T] genérico + BaseUoW con context manager — contratos que todos los módulos deben seguir

### Modified Capabilities

<!-- No hay capabilities existentes que cambien en este change -->

## Impact

- **Depende de**: C-01 (estructura de directorios, `.venv`, `requirements.txt`, `.env`)
- **Desbloquea**: C-03, C-04 (módulos de negocio que heredan de BaseRepository/BaseUoW), C-09 (frontend puede consumir `/health` para verificar conectividad)
- **APIs expuestas**: `GET /health` → `{"status": "ok"}`
- **Sin breaking changes** (es la primera versión del backend)
