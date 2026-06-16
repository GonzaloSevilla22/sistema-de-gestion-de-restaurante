# Design: C-10 — frontend-categorias

## Arquitectura

Patrón "Page como contenedor": `CategoriesPage` maneja todo el estado y las llamadas a la API. Los componentes hijos (`CategoriaList`, `CategoriaModal`) son presentacionales y reciben datos + callbacks por props.

## Estructura de archivos

```
frontend/src/
├── components/
│   └── categorias/
│       ├── CategoriaList.tsx   ← tabla TanStack Table
│       └── CategoriaModal.tsx  ← modal TanStack Form
└── pages/
    └── CategoriesPage.tsx      ← contenedor con queries + mutaciones
```

## Decisiones de diseño

1. **fetch nativo** en las funciones de la page (sin axios, sin capa de api/service separada).
2. **TanStack Query** para caché: `queryKey: ["categorias"]`. Invalidación con `invalidateQueries` tras create/update/delete.
3. **TanStack Form** v1 con `form.Field` render-prop y validación `onChange`.
4. **`key` prop en el modal** igual a `selected?.id ?? "new"` para forzar re-mount y re-inicializar el form al cambiar de entidad.
5. **Cierre del modal** al hacer click fuera del contenido o en el botón Cancelar.

## Flujo de datos

```
CategoriesPage
  useQuery("categorias")  →  GET /categorias
  useMutation(create)     →  POST /categorias
  useMutation(update)     →  PUT /categorias/{id}
  useMutation(delete)     →  DELETE /categorias/{id}
      │
      ├── CategoriaList(data, onEdit, onDelete)
      └── CategoriaModal(categoria, onSave, onClose)
```
