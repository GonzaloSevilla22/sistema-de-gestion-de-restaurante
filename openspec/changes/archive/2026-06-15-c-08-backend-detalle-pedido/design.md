## Context

El proyecto sigue el patrón Repository + UoW establecido en C-02 y aplicado uniformemente en C-03, C-04, C-05 y C-07. `DetallePedido` es la entidad de intersección entre `Pedido` y `Producto`, y es la más compleja del TP por sus dos FKs y el campo calculado `subtotal`.

Estado actual: `Pedido` existe en DB pero sin hijos. `Producto` existe con su categoría. La tabla `detalle_pedido` todavía no existe.

## Goals / Non-Goals

**Goals:**
- Crear el módulo `detalle_pedido` completo (model, schemas, repo, uow, service, router)
- Calcular `subtotal` automáticamente en `service.crear()` sin que el cliente lo envíe
- Agregar `relationship` bidireccional en `Pedido` y `Producto` para eager load
- Tests TDD completos (≥ 10 tests)

**Non-Goals:**
- Actualizar el `total` del `Pedido` al agregar/eliminar detalles (fuera del scope del TP)
- Validar stock de `Ingrediente` al crear un `DetallePedido`
- Paginación de resultados

## Decisions

### D-01: `subtotal` calculado en el service, no en el modelo

**Decisión**: calcular `subtotal = cantidad * precio_unitario` en `DetallePedidoService.crear()` antes de persistir.

**Alternativas consideradas**:
- Propiedad `@property` en el modelo ORM → no se persiste en DB, lo que complica queries/filtros
- `Column` con `default` lambda en SQLAlchemy → más difícil de testear en aislamiento

**Razón**: el service ya tiene acceso a los datos del DTO; mantiene la lógica de negocio en la capa correcta y facilita el testing unitario.

### D-02: `precio_unitario` lo envía el cliente (no se toma del Producto en el service)

**Decisión**: `DetallePedidoCreate` incluye `precio_unitario` como campo obligatorio.

**Razón**: el precio de un producto puede cambiar con el tiempo; el detalle del pedido debe registrar el precio al momento de la venta (snapshot). Esto es una regla de negocio estándar en sistemas de pedidos.

### D-03: Relaciones ORM en los modelos existentes

**Decisión**: agregar `relationship("DetallePedido", back_populates="pedido", cascade="all, delete-orphan")` en `Pedido` y `relationship("DetallePedido", back_populates="producto")` en `Producto`.

**Razón**: permite lazy/eager load estándar de SQLAlchemy sin queries manuales.

### D-04: `DetallePedidoResponse` incluye IDs de FK, no objetos anidados

**Decisión**: la respuesta incluye `pedido_id` y `producto_id` como enteros, no objetos anidados completos.

**Razón**: consistencia con el patrón usado en `ProductoResponse` (que incluye `categoria_id` pero también `categoria: CategoriaResponse`). Para `DetallePedidoResponse` se omite el anidado para mantener simplicidad; el cliente puede hacer requests separados si necesita el detalle completo.

## Risks / Trade-offs

- **FK inválida** → Mitigation: el service valida que existan `pedido_id` y `producto_id` antes de persistir; si no existen, retorna 404
- **Migración de schema**: agregar `relationship` en `Pedido` y `Producto` no rompe los tests existentes si los fixtures no cambian; los tests de pedidos usan `expire_on_commit=False` y `StaticPool` (patrón ya establecido en C-07)
- **Cascade delete**: `cascade="all, delete-orphan"` en `Pedido → DetallePedido` implica que eliminar un pedido elimina sus detalles; es el comportamiento correcto para este dominio
