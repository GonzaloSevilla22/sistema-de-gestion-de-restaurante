## Context

C-02 estableció `Base`, `BaseRepository[T]` y `BaseUoW`. C-03 es el primer módulo de negocio que aplica esos patrones a la entidad `Categoria`. Es también el primer módulo que crea una tabla en SQLite, por lo que sienta el patrón que repetirán C-04..C-08.

Estado al inicio: `backend/app/modules/` existe pero no tiene subdirectorio `categorias/`. La tabla `categorias` no existe en `app.db`.

## Goals / Non-Goals

**Goals:**
- Implementar el módulo completo `categorias/` siguiendo la arquitectura Router → Service → UoW → Repository → Model
- Exponer 5 endpoints REST que satisfacen las historias F-01..F-05
- Escribir suite TDD completa (tests de endpoint + tests de servicio con DB en memoria)
- Crear el patrón de referencia que los módulos C-04/C-05/C-07/C-08 copiarán

**Non-Goals:**
- No se implementa relación `Categoria → Producto` (eso es C-05)
- No se agrega autenticación ni autorización
- No se implementa paginación (el TP no la exige)
- No se crea UI (eso es C-10)

## Decisions

### D-01: Unicidad de `nombre` a nivel de modelo SQLAlchemy
`nombre` tiene `unique=True` en la columna SQLAlchemy. El Service captura la excepción de integridad y lanza `HTTPException(409)` con mensaje claro.
- Alternativa: validar unicidad en el service con una consulta previa → descartada por race condition teórica y por ser menos idiomático con SQLAlchemy.

### D-02: `descripcion` es nullable en modelo y schema
`descripcion: str | None = None` en el modelo y en los schemas. `CategoriaCreate` no lo requiere; `CategoriaUpdate` tampoco.
- Alternativa: requerir descripcion → descartada, el dominio no lo exige.

### D-03: `CategoriaUpdate` con todos los campos opcionales
`CategoriaUpdate` usa `nombre: str | None = None` y `descripcion: str | None = None`. El service aplica solo los campos que no sean `None` (update parcial).
- Alternativa: PUT total (todos los campos requeridos) → descartada porque el frontend puede querer actualizar solo el nombre sin afectar la descripción.

### D-04: Service lanza HTTPException, no retorna None
`CategoriaService.obtener(id)` lanza `HTTPException(404)` si no existe. `crear()` lanza `HTTPException(409)` en violación de unicidad. El router queda limpio (no if-None checks).
- Alternativa: devolver None y que el router maneje → descartada por duplicar lógica de error.

### D-05: `extra='forbid'` en Create y Update
`CategoriaCreate` y `CategoriaUpdate` usan `model_config = ConfigDict(extra='forbid')`. Previene que el cliente envíe campos no definidos.
- Alineado con regla dura del proyecto (CLAUDE.md).

### D-06: Tests de integración via TestClient + fixture de DB en memoria
Tests de endpoint usan `TestClient(app)` con la DB sobreescrita a `sqlite:///:memory:` via monkeypatch en conftest. Tests de servicio usan la DB en memoria directamente para aislar del router.
- Los tests de endpoint cubren happy path + 404 + 409.

## Risks / Trade-offs

- `unique=True` en nombre → Si se crea la tabla sin la constraint y ya hay datos, una migración futura fallaría. Sin Alembic en este TP, recrear la DB es el workaround.
- Actualización parcial en `CategoriaUpdate` → Si `nombre=None` en el body, no se actualiza. El cliente debe enviar explícitamente los campos que quiere cambiar.
- Sin paginación → Si la tabla crece mucho, `GET /categorias` puede devolver miles de registros. Aceptable en contexto académico.
