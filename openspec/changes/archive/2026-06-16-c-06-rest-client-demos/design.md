# Design: C-06 — rest-client-demos

## Estructura del archivo

```
backend/requests.http
```

### Formato REST Client
- Variable global `@baseUrl` arriba del todo
- Separador `###` entre requests
- `Content-Type: application/json` en todos los POST/PUT
- Comentarios `# ` para describir cada request

### Secciones

#### 1. Pedidos (5 requests)
| Request | Método | Path |
|---------|--------|------|
| Listar todos | GET | /pedidos |
| Crear pedido | POST | /pedidos |
| Obtener por id | GET | /pedidos/1 |
| Actualizar estado | PUT | /pedidos/1 |
| Eliminar | DELETE | /pedidos/1 |

Body POST mínimo:
```json
{ "estado": "pendiente", "total": 0.0 }
```

Body PUT (campos opcionales):
```json
{ "estado": "confirmado", "total": 1500.50 }
```

#### 2. DetallePedido (5 requests)
| Request | Método | Path |
|---------|--------|------|
| Listar todos | GET | /detalle-pedido |
| Crear detalle | POST | /detalle-pedido |
| Obtener por id | GET | /detalle-pedido/1 |
| Actualizar | PUT | /detalle-pedido/1 |
| Eliminar | DELETE | /detalle-pedido/1 |

Body POST (todos obligatorios):
```json
{ "pedido_id": 1, "producto_id": 1, "cantidad": 2, "precio_unitario": 750.25 }
```

Body PUT (opcionales):
```json
{ "cantidad": 3, "precio_unitario": 750.25 }
```

#### 3. Flujo encadenado (documentado con comentarios)
1. POST /pedidos → crea pedido id=1
2. POST /detalle-pedido → agrega detalle con pedido_id=1
3. GET /pedidos/1 → devuelve pedido con `detalles` anidados

## Decisiones
- Un solo archivo (no separados por módulo) para simplificar la entrega
- `DELETE /detalle-pedido/{id}` retorna 204 (sin body) — documentado en comentario
- Los ids hardcodeados asumen datos del seed; se indica en comentario que pueden variar
