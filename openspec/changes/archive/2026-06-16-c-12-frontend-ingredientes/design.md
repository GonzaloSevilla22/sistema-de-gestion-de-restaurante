# Design: C-12 — frontend-ingredientes

## Arquitectura

Mismo patrón que C-10. `IngredientsPage` es el contenedor. Ingrediente no tiene FK a otras entidades, por lo que no requiere queries adicionales.

## Estructura de archivos

```
frontend/src/
├── components/
│   └── ingredientes/
│       ├── IngredienteList.tsx   ← tabla TanStack Table
│       └── IngredienteModal.tsx  ← modal TanStack Form
└── pages/
    └── IngredientsPage.tsx       ← contenedor
```

## Decisiones de diseño

1. **`stock` como `number | null`**: el campo es opcional. En el form, `defaultValues.stock = ingrediente?.stock ?? null`. El input muestra vacío cuando es `null`, y convierte el string del input a `number | null`.
2. **Validación**: solo `nombre` y `unidad` son requeridos. `stock` no tiene validator.
3. **Visualización de stock null**: la tabla muestra `"—"` cuando stock es `null`.

## Flujo de datos

```
IngredientsPage
  useQuery("ingredientes")  →  GET /ingredientes
  useMutation(create)       →  POST /ingredientes
  useMutation(update)       →  PUT /ingredientes/{id}
  useMutation(delete)       →  DELETE /ingredientes/{id}
      │
      ├── IngredienteList(data, onEdit, onDelete)
      └── IngredienteModal(ingrediente, onSave, onClose)
```
