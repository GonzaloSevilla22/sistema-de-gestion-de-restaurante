# Spec: pedidos-crud

> Sincronizado desde c-07-backend-pedidos (2026-06-16)

## Requirements

### Requirement: Listar pedidos
El sistema SHALL exponer `GET /pedidos` que retorna la lista completa de pedidos en formato JSON con código 200.

#### Scenario: Lista vacía
- **WHEN** no existe ningún pedido en la base de datos
- **THEN** el endpoint retorna `200 OK` con un array vacío `[]`

#### Scenario: Lista con pedidos
- **WHEN** existen pedidos en la base de datos
- **THEN** el endpoint retorna `200 OK` con un array de objetos PedidoResponse (incluye `id`, `fecha`, `estado`, `total`)

---

### Requirement: Obtener pedido por ID con detalles
El sistema SHALL exponer `GET /pedidos/{id}` que retorna el pedido incluyendo la lista de sus detalles asociados (`detalles: list[DetallePedidoResponse]`).

#### Scenario: Pedido existente sin detalles
- **WHEN** se solicita `GET /pedidos/{id}` con un id válido y el pedido no tiene detalles
- **THEN** el endpoint retorna `200 OK` con el objeto PedidoResponse incluyendo `detalles: []`

#### Scenario: Pedido existente con detalles
- **WHEN** se solicita `GET /pedidos/{id}` con un id válido y el pedido tiene líneas de DetallePedido
- **THEN** el endpoint retorna `200 OK` con el objeto PedidoResponse y la lista `detalles` poblada con los `DetallePedidoResponse` correspondientes

#### Scenario: Pedido inexistente
- **WHEN** se solicita `GET /pedidos/{id}` con un id que no existe
- **THEN** el endpoint retorna `404 Not Found`

---

### Requirement: Crear pedido
El sistema SHALL exponer `POST /pedidos` que persiste un nuevo pedido y retorna `201 Created` con el objeto creado.

#### Scenario: Creación con estado válido
- **WHEN** se envía `POST /pedidos` con `estado: "pendiente"` y `total: 0.0`
- **THEN** el sistema persiste el pedido, asigna `id` autoincremental, asigna `fecha` con el timestamp actual, y retorna `201` con el PedidoResponse

#### Scenario: Estado inválido
- **WHEN** se envía `POST /pedidos` con `estado: "desconocido"`
- **THEN** el sistema retorna `422 Unprocessable Entity`

#### Scenario: Campos requeridos faltantes
- **WHEN** se envía `POST /pedidos` sin el campo `estado`
- **THEN** el sistema retorna `422 Unprocessable Entity`

---

### Requirement: Actualizar pedido
El sistema SHALL exponer `PUT /pedidos/{id}` que actualiza los campos `estado` y/o `total` del pedido indicado.

#### Scenario: Actualización de estado válida
- **WHEN** se envía `PUT /pedidos/{id}` con `estado: "confirmado"` para un pedido existente
- **THEN** el sistema persiste el cambio y retorna `200 OK` con el PedidoResponse actualizado

#### Scenario: Actualización de pedido inexistente
- **WHEN** se envía `PUT /pedidos/{id}` con un id que no existe
- **THEN** el sistema retorna `404 Not Found`

#### Scenario: Actualización con estado inválido
- **WHEN** se envía `PUT /pedidos/{id}` con `estado: "archivado"`
- **THEN** el sistema retorna `422 Unprocessable Entity`

---

### Requirement: Eliminar pedido
El sistema SHALL exponer `DELETE /pedidos/{id}` que elimina el pedido indicado.

#### Scenario: Eliminación de pedido existente
- **WHEN** se envía `DELETE /pedidos/{id}` con un id válido
- **THEN** el sistema elimina el pedido y retorna `200 OK`

#### Scenario: Eliminación de pedido inexistente
- **WHEN** se envía `DELETE /pedidos/{id}` con un id que no existe
- **THEN** el sistema retorna `404 Not Found`

---

### Requirement: Validación de estados permitidos
El sistema SHALL rechazar cualquier valor de `estado` que no sea uno de: `"pendiente"`, `"confirmado"`, `"entregado"`, `"cancelado"`.

#### Scenario: Estado pendiente aceptado
- **WHEN** se crea o actualiza un pedido con `estado: "pendiente"`
- **THEN** el sistema acepta el valor y persiste el pedido

#### Scenario: Estado fuera del conjunto válido
- **WHEN** se crea o actualiza un pedido con `estado: "pagado"` u otro valor no listado
- **THEN** el sistema retorna `422 Unprocessable Entity`
