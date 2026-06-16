# 06 — Funcionalidades

## Épica 1: CRUD Categorías (Frontend + Backend) — 10 pts

| ID | Historia |
|----|---------|
| F-01 | Como usuario, puedo ver la lista de categorías en una tabla (TanStack Table) |
| F-02 | Como usuario, puedo crear una nueva categoría desde un modal con formulario (TanStack Form) |
| F-03 | Como usuario, puedo editar una categoría existente abriendo el modal pre-poblado |
| F-04 | Como usuario, puedo eliminar una categoría con confirmación |
| F-05 | El backend expone GET /categorias, POST /categorias, PUT /categorias/{id}, DELETE /categorias/{id} |

## Épica 2: CRUD Productos (Frontend + Backend) — 10 pts

| ID | Historia |
|----|---------|
| F-06 | Como usuario, puedo ver la lista de productos en una tabla (TanStack Table) con columnas: nombre, precio, categoría |
| F-07 | Como usuario, puedo crear un nuevo producto con selector de categoría |
| F-08 | Como usuario, puedo editar un producto existente |
| F-09 | Como usuario, puedo eliminar un producto |
| F-10 | El backend expone GET /productos, POST /productos, PUT /productos/{id}, DELETE /productos/{id} |

## Épica 3: CRUD Ingredientes (Frontend + Backend) — 10 pts

| ID | Historia |
|----|---------|
| F-11 | Como usuario, puedo ver la lista de ingredientes en una tabla |
| F-12 | Como usuario, puedo crear un nuevo ingrediente (nombre, unidad, stock) |
| F-13 | Como usuario, puedo editar un ingrediente |
| F-14 | Como usuario, puedo eliminar un ingrediente |
| F-15 | El backend expone GET /ingredientes, POST /ingredientes, PUT /ingredientes/{id}, DELETE /ingredientes/{id} |

## Épica 4: Modal funcional — 15 pts

| ID | Historia |
|----|---------|
| F-16 | El modal se abre al pulsar "Nueva [entidad]" o "Editar" en la tabla |
| F-17 | El modal en modo edición tiene los campos pre-poblados con los datos actuales |
| F-18 | El modal se cierra al guardar exitosamente (POST/PUT exitoso) |
| F-19 | El modal se cierra al presionar "Cancelar" o hacer click fuera |
| F-20 | El estado del modal se controla con `useState` booleano |

## Épica 5: CRUD Pedidos — Backend + REST Client — 35 pts

| ID | Historia |
|----|---------|
| F-21 | El backend expone GET /pedidos — listar todos los pedidos |
| F-22 | El backend expone POST /pedidos — crear un pedido |
| F-23 | El backend expone PUT /pedidos/{id} — actualizar estado/total del pedido |
| F-24 | El backend expone DELETE /pedidos/{id} — eliminar un pedido |
| F-25 | El backend expone CRUD completo para DetallePedido con relación a Pedido |
| F-26 | Existe un archivo `.http` (REST Client) que demuestra todos los endpoints de Pedido y DetallePedido |

## Épica 6: Infraestructura y calidad — 20 pts

| ID | Historia |
|----|---------|
| F-27 | TypeScript: interfaces `Categoria`, `Producto`, `Ingrediente`, `Pedido`, `DetallePedido` definidas en `src/types/` |
| F-28 | Props tipados en todos los componentes `.tsx` |
| F-29 | Sin errores de TypeScript en consola |
| F-30 | Carpetas `src/components/` y `src/types/` organizadas correctamente |
| F-31 | Tailwind CSS aplicado (no CSS en línea ni módulos CSS) |
| F-32 | CORS configurado en el backend para `localhost:5173` |
| F-33 | Navbar con links a `/categories`, `/products`, `/ingredients` |
