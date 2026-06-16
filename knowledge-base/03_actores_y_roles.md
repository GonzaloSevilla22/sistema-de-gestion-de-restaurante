# 03 — Actores y Roles

## Actores del sistema

| Actor | Descripción |
|-------|-------------|
| Administrador (estudiante) | Usuario único que opera el sistema. Tiene acceso completo a todos los CRUDs. |
| Docente / Evaluador | No interactúa con el sistema en producción. Evalúa la entrega según la rúbrica. |

## Observación: sin autenticación

El TP **no requiere autenticación ni autorización**. Todos los endpoints de la API son públicos. No hay login, sesiones ni tokens.

## RBAC (tabla de permisos)

No aplica — sistema de un solo rol sin autenticación.

## Rutas públicas (frontend)

| Ruta | Página |
|------|--------|
| `/` | Redirige a `/categories` |
| `/categories` | CategoriesPage |
| `/products` | ProductsPage |
| `/ingredients` | IngredientsPage |

## Endpoints públicos (backend)

Todos los endpoints REST son públicos. CORS habilitado para `http://localhost:5173`.

| Prefijo | Módulo |
|---------|--------|
| `/categorias` | CRUD Categorías |
| `/productos` | CRUD Productos |
| `/ingredientes` | CRUD Ingredientes |
| `/pedidos` | CRUD Pedidos (solo backend) |
| `/detalle-pedido` | CRUD DetallePedido (solo backend) |
| `/health` | Health check |
| `/docs` | Swagger UI (FastAPI auto) |
