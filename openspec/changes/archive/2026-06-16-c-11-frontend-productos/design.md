# Design: C-11 — frontend-productos

## Arquitectura

Mismo patrón que C-10. `ProductsPage` es el contenedor. Diferencia clave: necesita dos queries (productos + categorías para el select del modal y para resolver el nombre en la tabla).

## Estructura de archivos

```
frontend/src/
├── components/
│   └── productos/
│       ├── ProductoList.tsx   ← tabla con categoría resuelta
│       └── ProductoModal.tsx  ← modal con select de categorías
└── pages/
    └── ProductsPage.tsx       ← contenedor
```

## Decisiones de diseño

1. **Nombre de categoría en tabla**: `ProductoList` recibe `categorias: Categoria[]` como prop. Resuelve `categoria_id → nombre` con `.find()` client-side. No se agrega `categoria` al tipo `Producto` porque el backend no lo devuelve anidado.
2. **Select de categorías en modal**: `ProductoModal` hace su propio `useQuery(["categorias"])`. Reutiliza la caché de TanStack Query (sin nueva petición si ya fue cargada por la page).
3. **`precio` tipado como `number`**: el input es `type="number"` con `parseFloat` en el onChange.
4. **`categoria_id` inicial en el modal**: si es nuevo producto y hay categorías, el select inicia con `0` (placeholder "Seleccionar..."). Si es edición, inicia con el id del producto.

## Flujo de datos

```
ProductsPage
  useQuery("productos")   →  GET /productos
  useQuery("categorias")  →  GET /categorias  (para tabla)
  useMutation(create)     →  POST /productos
  useMutation(update)     →  PUT /productos/{id}
  useMutation(delete)     →  DELETE /productos/{id}
      │
      ├── ProductoList(data, categorias, onEdit, onDelete)
      └── ProductoModal(producto, onSave, onClose)
              useQuery("categorias")  → caché (sin refetch)
```
