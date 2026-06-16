# Tasks: C-12 — frontend-ingredientes

## Tareas

- [x] 1.1 Crear `frontend/src/components/ingredientes/IngredienteList.tsx` con TanStack Table (columnas: nombre, unidad, stock, acciones)
- [x] 1.2 Crear `frontend/src/components/ingredientes/IngredienteModal.tsx` con TanStack Form (nombre y unidad requeridos, stock opcional)
- [x] 1.3 Implementar `frontend/src/pages/IngredientsPage.tsx` con useQuery + 3 useMutation + modal state
- [x] 1.4 Verificar build TypeScript sin errores (`pnpm tsc --noEmit`)

## Criterios de aceptación

- La página `/ingredients` lista todos los ingredientes del backend
- Stock mostrado como número o "—" si es null
- Stock editable como campo numérico opcional
- Sin errores de TypeScript
