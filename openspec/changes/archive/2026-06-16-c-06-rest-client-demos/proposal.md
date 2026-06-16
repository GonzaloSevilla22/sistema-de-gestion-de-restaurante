# Proposal: C-06 — rest-client-demos

## Qué
Crear el archivo `backend/requests.http` compatible con la extensión **REST Client** de VS Code.
Cubre los módulos Pedidos y DetallePedido con un flujo encadenado que sirve como demostración
end-to-end del backend.

## Por qué
El TP requiere explícitamente archivos `.http` para demostrar el CRUD de Pedidos y DetallePedido
sin necesidad de herramientas externas (Postman, curl). Con el servidor corriendo en
`localhost:8000`, el docente puede ejecutar cada request directamente desde VS Code.

## Alcance
- Un único archivo: `backend/requests.http`
- Sección `### Pedidos`: GET lista, POST crear, GET por id, PUT actualizar, DELETE
- Sección `### DetallePedido`: GET lista, POST crear, GET por id, PUT actualizar, DELETE
- Sección `### Flujo encadenado`: crear pedido → agregar detalle → consultar pedido con detalle
- Variable `@baseUrl = http://localhost:8000` al inicio

## Fuera de alcance
- Tests automatizados (no aplica a archivos `.http`)
- Cobertura de endpoints de Categorías, Productos e Ingredientes (ya cubiertos por Swagger)
