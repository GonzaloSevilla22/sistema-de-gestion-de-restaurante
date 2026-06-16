## Why

Los pedidos existen pero no tienen líneas de detalle: sin `DetallePedido` no es posible registrar qué productos se ordenaron ni en qué cantidad, lo que hace al módulo de pedidos inútil en la práctica. Este change cierra la brecha completando el modelo de ventas del TP.

## What Changes

- Nuevo modelo SQLAlchemy `DetallePedido` en `backend/app/modules/detalle_pedido/` con FK a `pedidos.id` y `productos.id`
- Cálculo automático de `subtotal = cantidad * precio_unitario` en el service al crear
- Schemas Pydantic: `DetallePedidoCreate`, `DetallePedidoUpdate`, `DetallePedidoResponse`
- Repository / UoW / Service / Router siguiendo el mismo patrón que los módulos anteriores
- Endpoints REST: `GET /detalle-pedido`, `GET /detalle-pedido/{id}`, `POST /detalle-pedido`, `PUT /detalle-pedido/{id}`, `DELETE /detalle-pedido/{id}`
- Registro del router en `main.py`
- Tests TDD completos con pytest + httpx (mínimo 10 tests)

## Capabilities

### New Capabilities

- `detalle-pedido-crud`: CRUD de líneas de detalle de pedido con cálculo automático de subtotal y relaciones ORM a Pedido y Producto

### Modified Capabilities

- `pedidos-crud`: se amplía la respuesta de `GET /pedidos/{id}` para incluir los detalles asociados (relación 1:N eager load)

## Impact

- **Nuevo módulo**: `backend/app/modules/detalle_pedido/` (6 archivos: models, schemas, repository, unit_of_work, service, router)
- **`backend/main.py`**: incluir el nuevo router
- **`backend/app/modules/pedidos/models.py`**: agregar `relationship("DetallePedido", back_populates="pedido")` y opcionalmente incluir detalles en `PedidoResponse`
- **`backend/app/modules/productos/models.py`**: agregar `relationship("DetallePedido", back_populates="producto")`
- **Tests**: `backend/tests/test_detalle_pedido_models.py`, `test_detalle_pedido_service.py`, `test_detalle_pedido_router.py`
- Desbloquea C-06 (`rest-client-demos`) que depende de este change
