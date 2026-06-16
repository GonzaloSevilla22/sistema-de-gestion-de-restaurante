## 1. Modelo ORM y relaciones

- [x] 1.1 Crear `backend/app/modules/detalle_pedido/__init__.py` (vacío)
- [x] 1.2 Crear `backend/app/modules/detalle_pedido/models.py` con clase `DetallePedido` (id, pedido_id FK, producto_id FK, cantidad, precio_unitario, subtotal) y llamar `Base.metadata.create_all()`
- [x] 1.3 Agregar `relationship("DetallePedido", back_populates="pedido", cascade="all, delete-orphan")` en `backend/app/modules/pedidos/models.py` → clase `Pedido`
- [x] 1.4 Agregar `relationship("DetallePedido", back_populates="producto")` en `backend/app/modules/productos/models.py` → clase `Producto`

## 2. Schemas Pydantic

- [x] 2.1 Crear `backend/app/modules/detalle_pedido/schemas.py` con `DetallePedidoCreate` (pedido_id, producto_id, cantidad, precio_unitario; `extra='forbid'`), `DetallePedidoUpdate` (todos opcionales; `extra='forbid'`), `DetallePedidoResponse` (incluye id y subtotal)
- [x] 2.2 Actualizar `PedidoResponse` en `backend/app/modules/pedidos/schemas.py` para incluir `detalles: list[DetallePedidoResponse] = []`

## 3. Repository y Unit of Work

- [x] 3.1 Crear `backend/app/modules/detalle_pedido/repository.py` con `DetallePedidoRepository(BaseRepository[DetallePedido])`
- [x] 3.2 Crear `backend/app/modules/detalle_pedido/unit_of_work.py` con `DetallePedidoUoW(BaseUoW)`

## 4. Service

- [x] 4.1 Crear `backend/app/modules/detalle_pedido/service.py` con `DetallePedidoService` y métodos: `listar()`, `obtener(id)`, `crear(data)`, `actualizar(id, data)`, `eliminar(id)`
- [x] 4.2 En `crear()`: calcular `subtotal = data.cantidad * data.precio_unitario` antes de persistir; validar que `pedido_id` y `producto_id` existen (retornar 404 si no)
- [x] 4.3 En `actualizar()`: recalcular `subtotal` si se modificó `cantidad` o `precio_unitario`

## 5. Router y registro en main

- [x] 5.1 Crear `backend/app/modules/detalle_pedido/router.py` con endpoints: `GET /detalle-pedido`, `GET /detalle-pedido/{id}`, `POST /detalle-pedido` (status 201), `PUT /detalle-pedido/{id}`, `DELETE /detalle-pedido/{id}` (status 204)
- [x] 5.2 Registrar el router en `backend/main.py` con `prefix="/detalle-pedido"`

## 6. Tests TDD

- [x] 6.1 Crear `backend/tests/test_detalle_pedido_models.py`: tests unitarios del modelo (campos, tipos, relaciones) — correr RED antes de implementar el modelo
- [x] 6.2 Crear `backend/tests/test_detalle_pedido_service.py`: tests del service (listar vacío, crear con subtotal correcto, validación FK inválida, actualizar recalculando subtotal, eliminar) — usar fixture `db_session` de `conftest.py`
- [x] 6.3 Crear `backend/tests/test_detalle_pedido_router.py`: tests de integración con `TestClient` (GET lista, GET por id, POST 201, PUT 200, DELETE 204, 404 en id inexistente, 422 en campos extra)
- [x] 6.4 Correr `pytest backend/tests/ -v` y verificar que todos los tests existentes (≥ 128) siguen pasando (safety net)

## 7. Verificación final

- [x] 7.1 Levantar el servidor (`cd backend && .venv/Scripts/uvicorn main:app --reload`) y verificar `GET http://localhost:8000/docs` muestra los endpoints `/detalle-pedido`
- [x] 7.2 Confirmar que `GET /pedidos/{id}` devuelve campo `detalles` en la respuesta
