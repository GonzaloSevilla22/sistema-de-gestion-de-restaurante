## 1. Modelo y esquemas

- [x] 1.1 Crear `backend/app/modules/pedidos/__init__.py` (vacío)
- [x] 1.2 Crear `backend/app/modules/pedidos/models.py` — clase `Pedido` con campos `id`, `fecha` (default=`datetime.utcnow`), `estado` (str), `total` (float); llamar `Base.metadata.create_all(engine)` en el archivo
- [x] 1.3 Crear `backend/app/modules/pedidos/schemas.py` — `PedidoCreate` (estado, total), `PedidoUpdate` (estado opcional, total opcional), `PedidoResponse` (id, fecha, estado, total); `model_config = ConfigDict(extra='forbid')` en Create y Update; `from_attributes = True` en Response

## 2. Repository y Unit of Work

- [x] 2.1 Crear `backend/app/modules/pedidos/repository.py` — `PedidoRepository(BaseRepository[Pedido])` (hereda get_all, get_by_id, add, update, delete sin override)
- [x] 2.2 Crear `backend/app/modules/pedidos/unit_of_work.py` — `PedidoUoW(BaseUoW)` con propiedad `self.pedidos: PedidoRepository`

## 3. Service

- [x] 3.1 Crear `backend/app/modules/pedidos/service.py` — `PedidoService` con métodos:
  - `listar() → list[Pedido]`
  - `obtener(id: int) → Pedido` (lanza `HTTPException 404` si no existe)
  - `crear(data: PedidoCreate) → Pedido` (valida estado antes de persistir)
  - `actualizar(id: int, data: PedidoUpdate) → Pedido` (valida estado si se provee)
  - `eliminar(id: int) → bool` (lanza `HTTPException 404` si no existe)
- [x] 3.2 Implementar constante `ESTADOS_VALIDOS = {"pendiente", "confirmado", "entregado", "cancelado"}` y usarla en `crear` y `actualizar`

## 4. Router

- [x] 4.1 Crear `backend/app/modules/pedidos/router.py` con prefix `/pedidos` — endpoints:
  - `GET /pedidos` → `listar_pedidos()`
  - `GET /pedidos/{id}` → `obtener_pedido(id)` (404 si no existe)
  - `POST /pedidos` → `crear_pedido(data)` → 201
  - `PUT /pedidos/{id}` → `actualizar_pedido(id, data)` (404 si no existe, 422 si estado inválido)
  - `DELETE /pedidos/{id}` → `eliminar_pedido(id)` (404 si no existe)
- [x] 4.2 Registrar el router en `backend/main.py` con `app.include_router(pedidos_router)`

## 5. Tests (TDD: RED → GREEN → REFACTOR)

- [x] 5.1 Crear `backend/tests/test_pedidos_model.py` — tests del modelo ORM:
  - Crear un pedido, verificar que `fecha` no es None y `estado`/`total` se persisten
- [x] 5.2 Crear `backend/tests/test_pedidos_service.py` — tests unitarios del service (StaticPool):
  - `test_listar_vacio`, `test_crear_estado_valido`, `test_crear_estado_invalido`, `test_obtener_existente`, `test_obtener_inexistente`, `test_actualizar_estado`, `test_actualizar_inexistente`, `test_eliminar`, `test_eliminar_inexistente`
- [x] 5.3 Crear `backend/tests/test_pedidos_endpoints.py` — tests de integración HTTP (TestClient + StaticPool):
  - `GET /pedidos` vacío → 200 []
  - `POST /pedidos` estado válido → 201 con id y fecha
  - `POST /pedidos` estado inválido → 422
  - `GET /pedidos/{id}` existente → 200
  - `GET /pedidos/{id}` inexistente → 404
  - `PUT /pedidos/{id}` cambio de estado → 200
  - `PUT /pedidos/{id}` inexistente → 404
  - `DELETE /pedidos/{id}` existente → 200
  - `DELETE /pedidos/{id}` inexistente → 404
- [x] 5.4 Ejecutar `pytest backend/tests/test_pedidos_*.py -v` → 35/35 GREEN
- [x] 5.5 Ejecutar suite completa `pytest backend/ -v` → 128/128 GREEN (sin regresiones)

## 6. Seed y verificación

- [x] 6.1 Agregar 2 pedidos de ejemplo en `backend/seed.py`:
  ```python
  {"estado": "pendiente", "total": 0.0},
  {"estado": "confirmado", "total": 250.0},
  ```
- [x] 6.2 Verificar manualmente `GET http://localhost:8000/pedidos` retorna los pedidos (opcional, con el servidor corriendo)
