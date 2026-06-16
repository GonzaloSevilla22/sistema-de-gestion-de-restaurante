# Proposal: C-05 — backend-productos

## Resumen

Implementar el módulo CRUD completo de **Producto** en el backend FastAPI. Producto tiene una FK obligatoria a `categorias.id`, lo que introduce validación de integridad referencial en el service.

## Motivación

El TP requiere gestionar el catálogo de productos, cada uno asociado a una categoría. Es el segundo módulo con relación de dominio (Categoria 1:N Producto).

## Alcance

- `app/modules/productos/models.py` — modelo ORM `Producto` con FK a `categorias.id`
- `app/modules/productos/schemas.py` — `ProductoCreate`, `ProductoUpdate`, `ProductoResponse`
- `app/modules/productos/repository.py` — `ProductoRepository(BaseRepository[Producto])`
- `app/modules/productos/unit_of_work.py` — `ProductoUoW` con `CategoriaRepository` para validación FK
- `app/modules/productos/service.py` — CRUD con 404 si categoría referenciada no existe
- `app/modules/productos/router.py` — 5 endpoints REST bajo `/productos`
- `main.py` — registro del router
- `seed.py` — seed data de 4 productos de muestra
- Tests TDD: 27 tests cubriendo model, schemas, service y endpoints

## Fuera de alcance

- Relación Producto ↔ Ingrediente (no especificada en el TP)
- Eager load de `categoria` en `ProductoResponse` (se devuelve `categoria_id`, no el objeto anidado)
- UI frontend (cubierto en C-11)

## Dependencias

- C-03 `backend-categorias` (tabla `categorias` y `CategoriaRepository`)
