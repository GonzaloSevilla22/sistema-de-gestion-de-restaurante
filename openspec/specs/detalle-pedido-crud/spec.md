# Spec: detalle-pedido-crud

> Sincronizado desde c-08-backend-detalle-pedido (2026-06-15)

## Requirements

### Requirement: Listar detalles de pedido
El sistema SHALL exponer `GET /detalle-pedido` que retorna la lista de todos los detalles registrados.

#### Scenario: Lista vacía
- **WHEN** no hay detalles registrados
- **THEN** el endpoint retorna 200 con lista vacía `[]`

#### Scenario: Lista con registros
- **WHEN** existen detalles en DB
- **THEN** el endpoint retorna 200 con lista de objetos `DetallePedidoResponse`

---

### Requirement: Obtener detalle por ID
El sistema SHALL exponer `GET /detalle-pedido/{id}` que retorna un único detalle.

#### Scenario: Detalle existente
- **WHEN** se solicita un ID que existe
- **THEN** el endpoint retorna 200 con el `DetallePedidoResponse` correspondiente

#### Scenario: Detalle inexistente
- **WHEN** se solicita un ID que no existe
- **THEN** el endpoint retorna 404 con mensaje de error

---

### Requirement: Crear detalle de pedido
El sistema SHALL exponer `POST /detalle-pedido` que crea una nueva línea de detalle.

#### Scenario: Creación exitosa
- **WHEN** se envía un body válido con `pedido_id`, `producto_id`, `cantidad` y `precio_unitario`
- **THEN** el endpoint retorna 201 con el detalle creado incluyendo `subtotal` calculado y `id` asignado

#### Scenario: Subtotal calculado automáticamente
- **WHEN** se crea un detalle con `cantidad=2` y `precio_unitario=10.0`
- **THEN** el campo `subtotal` en la respuesta es `20.0`

#### Scenario: Pedido inexistente
- **WHEN** se envía un `pedido_id` que no existe en DB
- **THEN** el endpoint retorna 404 con mensaje indicando pedido no encontrado

#### Scenario: Producto inexistente
- **WHEN** se envía un `producto_id` que no existe en DB
- **THEN** el endpoint retorna 404 con mensaje indicando producto no encontrado

#### Scenario: Campos extra rechazados
- **WHEN** se envía un body con campos no definidos en el schema (ej: `subtotal`)
- **THEN** el endpoint retorna 422

---

### Requirement: Actualizar detalle de pedido
El sistema SHALL exponer `PUT /detalle-pedido/{id}` que actualiza una línea existente.

#### Scenario: Actualización exitosa
- **WHEN** se envía un body válido para un ID existente
- **THEN** el endpoint retorna 200 con el detalle actualizado; si se modificó `cantidad` o `precio_unitario`, `subtotal` se recalcula

#### Scenario: Detalle inexistente
- **WHEN** se intenta actualizar un ID que no existe
- **THEN** el endpoint retorna 404

---

### Requirement: Eliminar detalle de pedido
El sistema SHALL exponer `DELETE /detalle-pedido/{id}` que elimina una línea.

#### Scenario: Eliminación exitosa
- **WHEN** se elimina un ID existente
- **THEN** el endpoint retorna 204 y el detalle ya no aparece en `GET /detalle-pedido`

#### Scenario: Detalle inexistente
- **WHEN** se intenta eliminar un ID que no existe
- **THEN** el endpoint retorna 404
