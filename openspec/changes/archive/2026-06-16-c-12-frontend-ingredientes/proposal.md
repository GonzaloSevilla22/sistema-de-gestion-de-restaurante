# Proposal: C-12 — frontend-ingredientes

## Qué
Implementar la pantalla CRUD completa de Ingredientes en el frontend React/TypeScript.

## Por qué
El backend de ingredientes (C-04) ya expone todos los endpoints REST. Ingrediente no tiene FK a otras entidades, lo que hace este módulo independiente.

## Alcance
- `IngredienteList.tsx`: tabla TanStack Table (columnas: nombre, unidad, stock, acciones)
- `IngredienteModal.tsx`: modal con TanStack Form (campos: nombre requerido, unidad requerida, stock opcional numérico)
- `IngredientsPage.tsx`: página contenedora con useQuery + 3 useMutation + gestión de estado del modal
- Fetch nativo contra `http://localhost:8000/ingredientes`
- `stock` tipado como `number | null`

## Fuera de alcance
- Paginación
- Alertas de stock mínimo
