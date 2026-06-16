## Why

El módulo de Pedidos es la capa de transacciones del sistema: sin él no existe historial de ventas ni se puede asociar DetallePedido a un pedido real. Implementarlo ahora desbloquea C-08 (DetallePedido) y, en cascada, C-06 (REST Client demo), cerrando el camino crítico del backend.

## What Changes

- Nuevo módulo `backend/app/modules/pedidos/` con arquitectura completa (models, schemas, repository, unit_of_work, service, router).
- Modelo `Pedido` con campos: `id`, `fecha` (default=now), `estado` (str), `total` (float).
- CRUD completo expuesto en `/pedidos`: GET all, GET by id, POST, PUT, DELETE.
- Estados válidos: `"pendiente"`, `"confirmado"`, `"entregado"`, `"cancelado"`.
- Router registrado en `main.py`.
- Tests unitarios y de integración siguiendo el patrón TDD establecido en C-03/C-04/C-05.
- Seed data con 2 pedidos de ejemplo.

## Capabilities

### New Capabilities

- `pedidos-crud`: CRUD completo del recurso Pedido. Cubre las historias F-21, F-22, F-23, F-24 de la Épica 5.

### Modified Capabilities

<!-- Sin cambios de requisitos en capabilities existentes -->

## Impact

- **Nuevo archivo**: `backend/app/modules/pedidos/` (6 archivos: models, schemas, repository, unit_of_work, service, router)
- **Modificado**: `backend/main.py` — incluye el nuevo router de pedidos
- **Modificado**: `backend/seed.py` — agrega pedidos de ejemplo
- **Nuevos tests**: `backend/tests/test_pedidos_*.py` (~25-30 tests)
- **Desbloquea**: C-08 `backend-detalle-pedido` (requiere C-05 ✓ + C-07 ✓)
- **Sin cambios** a módulos existentes (Categoria, Producto, Ingrediente)
