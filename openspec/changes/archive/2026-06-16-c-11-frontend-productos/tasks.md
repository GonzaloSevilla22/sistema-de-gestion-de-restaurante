# Tasks: C-11 — frontend-productos

## Tareas

- [x] 1.1 Crear `frontend/src/components/productos/ProductoList.tsx` con TanStack Table (columnas: nombre, precio, categoría, descripción, acciones)
- [x] 1.2 Crear `frontend/src/components/productos/ProductoModal.tsx` con TanStack Form y select de categorías
- [x] 1.3 Implementar `frontend/src/pages/ProductsPage.tsx` con useQuery x2 + 3 useMutation + modal state
- [x] 1.4 Verificar build TypeScript sin errores (`pnpm tsc --noEmit`)

## Criterios de aceptación

- La página `/products` lista todos los productos con nombre de categoría resuelto
- El formulario de nuevo/editar producto incluye select de categorías cargado desde la API
- Precio ingresado como número, validado > 0
- Sin errores de TypeScript
