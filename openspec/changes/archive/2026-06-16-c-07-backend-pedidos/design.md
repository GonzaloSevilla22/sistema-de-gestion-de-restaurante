## Context

El proyecto ya tiene tres módulos CRUD funcionando (categorias, ingredientes, productos) con el patrón Repository + UoW establecido en C-02. Todos los tests suman 93 GREEN. El módulo `pedidos` sigue exactamente la misma arquitectura; la única particularidad es el campo `fecha` con default del lado del ORM y la validación del enum de estados en el service layer.

## Goals / Non-Goals

**Goals:**
- Implementar el módulo `pedidos` con CRUD completo siguiendo el patrón ya establecido.
- Validar que `estado` sea uno de los cuatro valores permitidos antes de persistir.
- Cubrir todos los escenarios con tests TDD (RED → GREEN → REFACTOR).
- Registrar el router en `main.py` y agregar seed data.

**Non-Goals:**
- No se implementa relación con `DetallePedido` en este change (eso es C-08).
- No hay autenticación ni autorización.
- No se actualiza el `total` del pedido automáticamente al agregar detalles (eso es responsabilidad del service de DetallePedido en C-08).
- Sin paginación ni filtros avanzados (fuera del alcance del TP).

## Decisions

### D-01: Validación de estado en el service, no en Pydantic
- **Decisión**: El service valida que `estado` esté en `["pendiente", "confirmado", "entregado", "cancelado"]` y lanza `ValueError` si no lo está. FastAPI convierte el `ValueError` en HTTP 422.
- **Alternativa descartada**: `Literal["pendiente", ...]` en Pydantic. Es más explícito pero acopla el dominio al schema. Mantener la validación en el service es consistente con el patrón ya usado para FK en C-05.

### D-02: `fecha` con default en el modelo ORM
- **Decisión**: `fecha = Column(DateTime, default=datetime.utcnow)` en el modelo SQLAlchemy. No se expone `fecha` en `PedidoCreate` (el usuario no la provee).
- **Alternativa descartada**: `default_factory` en Pydantic. El default debe vivir en la DB / ORM para ser consistente sin importar el origen del dato.

### D-03: `total` como campo mutable
- **Decisión**: `total` se incluye en `PedidoCreate` y `PedidoUpdate`. El valor inicial puede ser `0.0` y será actualizado por C-08 cuando se agreguen detalles.
- **Rationale**: El TP no especifica cálculo automático en la creación del pedido; la responsabilidad de recalcular `total` pertenece al service de DetallePedido.

### D-04: Patrón de tests idéntico a C-03/C-04/C-05
- `test_pedidos_model.py` — unit tests del modelo.
- `test_pedidos_service.py` — tests del service con DB en memoria (StaticPool).
- `test_pedidos_router.py` — tests de integración HTTP con TestClient.

## Risks / Trade-offs

- **[Riesgo] `datetime.utcnow` deprecado en Python 3.12** → Migración: usar `datetime.now(timezone.utc)` si el intérprete lanza warning. Para el TP académico es aceptable.
- **[Trade-off] `total` no se recalcula en tiempo real** → El docente puede verificarlo manualmente con el REST Client de C-08. Aceptable en el contexto académico.
