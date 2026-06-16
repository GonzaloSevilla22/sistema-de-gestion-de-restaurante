# Proposal: C-04 — backend-ingredientes

## Resumen

Implementar el módulo CRUD completo de **Ingrediente** en el backend FastAPI, siguiendo la misma arquitectura en capas que el módulo `categorias` (C-03): models → schemas → repository → UoW → service → router.

## Motivación

El TP requiere gestionar ingredientes del catálogo. Ingrediente es una entidad standalone (sin FK a otras entidades) con campos: nombre, unidad de medida y stock opcional.

## Alcance

- `app/modules/ingredientes/models.py` — modelo ORM `Ingrediente`
- `app/modules/ingredientes/schemas.py` — `IngredienteCreate`, `IngredienteUpdate`, `IngredienteResponse`
- `app/modules/ingredientes/repository.py` — `IngredienteRepository(BaseRepository[Ingrediente])`
- `app/modules/ingredientes/unit_of_work.py` — `IngredienteUoW(BaseUoW)`
- `app/modules/ingredientes/service.py` — `IngredienteService` con CRUD completo
- `app/modules/ingredientes/router.py` — 5 endpoints REST bajo `/ingredientes`
- `main.py` — registro del router
- `seed.py` — seed data real (sin graceful fallback)
- Tests TDD: 28 tests cubriendo model, schemas, UoW, service y endpoints

## Fuera de alcance

- Relación Ingrediente ↔ Producto (no especificada en el TP — ver PA-05 en KB)
- UI frontend (cubierto en C-12)

## Dependencias

- C-02 `backend-core-infrastructure` (BaseRepository, BaseUoW, Base)
