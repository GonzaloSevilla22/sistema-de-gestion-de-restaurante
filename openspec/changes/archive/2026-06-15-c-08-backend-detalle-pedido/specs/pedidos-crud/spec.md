## MODIFIED Requirements

### Requirement: Obtener pedido por ID con detalles
El sistema SHALL exponer `GET /pedidos/{id}` que retorna el pedido incluyendo la lista de sus detalles asociados (`detalles: list[DetallePedidoResponse]`).

#### Scenario: Pedido sin detalles
- **WHEN** se solicita un pedido que existe pero no tiene detalles
- **THEN** el endpoint retorna 200 con el pedido y `detalles: []`

#### Scenario: Pedido con detalles
- **WHEN** se solicita un pedido que tiene una o más líneas de `DetallePedido`
- **THEN** el endpoint retorna 200 con el pedido y la lista `detalles` poblada con los `DetallePedidoResponse` correspondientes
