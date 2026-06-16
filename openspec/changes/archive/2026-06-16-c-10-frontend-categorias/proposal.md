# Proposal: C-10 — frontend-categorias

## Qué
Implementar la pantalla CRUD completa de Categorías en el frontend React/TypeScript.

## Por qué
El backend de categorías (C-03) ya expone todos los endpoints REST. Falta la interfaz de usuario que permita al usuario listar, crear, editar y eliminar categorías desde el navegador.

## Alcance
- `CategoriaList.tsx`: tabla TanStack Table (columnas: nombre, descripción, acciones)
- `CategoriaModal.tsx`: modal con TanStack Form para crear/editar (campos: nombre requerido, descripción opcional)
- `CategoriesPage.tsx`: página contenedora con useQuery + 3 useMutation + gestión de estado del modal
- Fetch nativo (sin axios) contra `http://localhost:8000/categorias`
- Invalidación de caché tras cada mutación exitosa

## Fuera de alcance
- Paginación
- Búsqueda/filtrado
- Confirmación de eliminación (dialog)
