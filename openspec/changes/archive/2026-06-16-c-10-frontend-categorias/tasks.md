# Tasks: C-10 — frontend-categorias

## Tareas

- [x] 1.1 Crear `frontend/src/components/categorias/CategoriaList.tsx` con TanStack Table (columnas: nombre, descripción, acciones)
- [x] 1.2 Crear `frontend/src/components/categorias/CategoriaModal.tsx` con TanStack Form (nombre requerido, descripción opcional)
- [x] 1.3 Implementar `frontend/src/pages/CategoriesPage.tsx` con useQuery + 3 useMutation + modal state
- [x] 1.4 Verificar build TypeScript sin errores (`pnpm tsc --noEmit`)

## Criterios de aceptación

- La página `/categories` lista todas las categorías del backend
- El botón "+ Nueva Categoría" abre el modal en modo creación
- El botón "Editar" abre el modal pre-poblado con los datos de la categoría seleccionada
- El botón "Eliminar" elimina la categoría y refresca la tabla
- El modal se cierra al guardar exitosamente, al cancelar, o al hacer click fuera
- Sin errores de TypeScript
