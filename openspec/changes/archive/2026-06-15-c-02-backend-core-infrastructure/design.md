## Context

El proyecto TP5 construye un sistema de catálogo tipo restaurante (FastAPI + SQLite). C-01 creó la estructura de directorios y el entorno virtual; este change establece los contratos de infraestructura que todos los módulos de negocio (C-03..C-08) deben respetar. La capa de infraestructura ya fue implementada como parte del scaffolding de C-01; este change la documenta y verifica formalmente.

Estado actual al inicio del change:
- `app/core/config.py`, `database.py`, `repository.py`, `unit_of_work.py` — ya existen con implementación completa
- `main.py` con CORS y health router — ya existe
- `seed.py` — **FALTANTE**: debe crearse

## Goals / Non-Goals

**Goals:**
- Formalizar los contratos de `BaseRepository[T]` y `BaseUoW` como la interfaz que todos los módulos deben extender
- Verificar que `GET /health` responde 200 con `{"status": "ok"}`
- Crear `seed.py` con datos iniciales de categorías e ingredientes
- Documentar la configuración CORS y las convenciones de naming

**Non-Goals:**
- No se crean modelos SQLAlchemy de negocio (eso es C-03..C-08)
- No se implementan endpoints de negocio
- No se configura autenticación ni autorización
- No se agrega un ORM alternativo ni migrations (Alembic)

## Decisions

### D-01: SQLite con `check_same_thread=False`
SQLite por defecto rechaza acceso desde múltiples hilos. FastAPI es ASGI y puede acceder a la DB desde distintos workers. Se usa `connect_args={"check_same_thread": False}` para contextos de desarrollo académico.
- Alternativa considerada: PostgreSQL — descartada por complejidad de setup en entorno educativo.

### D-02: `BaseRepository[T]` con Generic + TypeVar
Se usa `Generic[T]` y `TypeVar("T")` para que cada repositorio de módulo herede tipado estricto. Los módulos hacen `class CategoriaRepository(BaseRepository[Categoria])` sin reescribir métodos CRUD básicos.
- Alternativa considerada: mixin sin generics — descartada por pérdida de type hints.

### D-03: `BaseUoW` con context manager explícito
`__enter__`/`__exit__` con rollback automático en excepción. Los módulos hacen `with CategoriaUoW() as uow:` para operaciones transaccionales. El commit se hace al salir limpiamente del bloque `with`.
- Alternativa considerada: dependency injection de sesión directa al router — descartada por falta de encapsulación transaccional.

### D-04: `get_db()` como FastAPI dependency vía `yield`
Para compatibilidad con el pattern de endpoint FastAPI estándar, se expone `get_db()` con `yield`. Esto permite inyectar sesiones en routers que no usen UoW (ej: consultas de solo lectura simples).

### D-05: `pydantic-settings` para configuración
`Settings` hereda de `BaseSettings` y lee `DATABASE_URL` del archivo `.env`. Facilita el cambio de SQLite a PostgreSQL cambiando solo la variable de entorno sin tocar código.

## Risks / Trade-offs

- `check_same_thread=False` → En producción real esto sería un riesgo; para el TP académico es aceptable.
- Sin Alembic → Cambios de schema requieren borrar `app.db` y recrear tablas con `Base.metadata.create_all()`. Suficiente para el TP.
- `BaseUoW` abre sesión en `__init__` → La sesión se crea aunque no se use; aceptable en contexto académico con SQLite.
