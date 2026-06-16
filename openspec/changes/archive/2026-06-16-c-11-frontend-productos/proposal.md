# Proposal: C-11 — frontend-productos

## Qué
Implementar la pantalla CRUD completa de Productos en el frontend React/TypeScript.

## Por qué
El backend de productos (C-05) ya expone todos los endpoints REST. El producto tiene FK a categoría, por lo que el formulario necesita un select que cargue las categorías existentes.

## Alcance
- `ProductoList.tsx`: tabla TanStack Table (columnas: nombre, precio, categoría, descripción, acciones)
- `ProductoModal.tsx`: modal con TanStack Form (campos: nombre, descripción, precio numérico, select de categoría)
- `ProductsPage.tsx`: página contenedora con useQuery para productos + useQuery para categorías + 3 useMutation
- Fetch nativo contra `http://localhost:8000/productos` y `http://localhost:8000/categorias`
- El nombre de categoría se resuelve client-side desde la lista de categorías

## Fuera de alcance
- Paginación
- Filtrado por categoría
