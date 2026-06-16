# 07 — Flujos Principales

## Flujo 1: Crear una Categoría (extremo a extremo)

```
Usuario
  │
  ├─► Navega a /categories
  │     └─► CategoriesPage monta → useQuery fetch GET /categorias
  │               └─► Lista renderizada en TanStack Table
  │
  ├─► Click "Nueva categoría"
  │     └─► useState(true) → CategoriaModal abre
  │               └─► TanStack Form renderiza campos vacíos
  │
  ├─► Completa nombre + descripción → submit
  │     └─► useMutation → fetch POST /categorias {nombre, descripcion}
  │               └─► FastAPI valida Pydantic → persiste en DB
  │                         └─► 201 Created {id, nombre, descripcion}
  │
  └─► Modal cierra → useQuery invalida caché → tabla se actualiza
```

## Flujo 2: Editar un Producto

```
Usuario
  │
  ├─► Click "Editar" en fila de la tabla
  │     └─► producto seleccionado guardado en estado de página
  │               └─► modal abre con TanStack Form pre-poblado
  │
  ├─► Modifica precio → submit
  │     └─► useMutation → fetch PUT /productos/{id} {precio: nuevo_precio}
  │               └─► FastAPI valida y persiste
  │                         └─► 200 OK {id, nombre, precio_actualizado, ...}
  │
  └─► Modal cierra → tabla se refresca
```

## Flujo 3: Eliminar un Ingrediente

```
Usuario
  │
  ├─► Click "Eliminar" en fila de la tabla
  │     └─► (opcional) confirmación en UI
  │
  ├─► useMutation → fetch DELETE /ingredientes/{id}
  │     └─► FastAPI borra registro
  │               └─► 200 OK o 204 No Content
  │
  └─► tabla se refresca (ingrediente ya no aparece)
```

## Flujo 4: Crear un Pedido (solo backend, via REST Client)

```
REST Client (.http)
  │
  ├─► POST http://localhost:8000/pedidos
  │   Content-Type: application/json
  │   { "estado": "pendiente", "total": 0.0 }
  │     └─► FastAPI → PedidoService.create() → PedidoRepository.add()
  │               └─► 201 { "id": 1, "fecha": "...", "estado": "pendiente", "total": 0.0 }
  │
  ├─► POST http://localhost:8000/detalle-pedido
  │   { "pedido_id": 1, "producto_id": 2, "cantidad": 3, "precio_unitario": 150.0 }
  │     └─► FastAPI persiste → devuelve el detalle creado
  │
  └─► GET /pedidos/1 → verifica estado del pedido con sus detalles
```

## Flujo 5: Navegación SPA

```
App.tsx (solo routing)
  │
  ├─► <BrowserRouter>
  │     ├─► <Navbar> ── links: /categories | /products | /ingredients
  │     └─► <Routes>
  │               ├─► / → redirect a /categories
  │               ├─► /categories → <CategoriesPage>
  │               ├─► /products → <ProductsPage>
  │               └─► /ingredients → <IngredientsPage>
  │
  └─► Cada <Page> es autónoma: gestiona su propio estado, queries, mutaciones y modal
```

## Ciclo fetch en el frontend (sin librerías extra)

```typescript
// Patrón estándar con fetch nativo
const fetchCategorias = async (): Promise<Categoria[]> => {
  const res = await fetch("http://localhost:8000/categorias");
  if (!res.ok) throw new Error("Error al cargar categorías");
  return res.json();
};

const createCategoria = async (data: CategoriaCreate): Promise<Categoria> => {
  const res = await fetch("http://localhost:8000/categorias", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  if (!res.ok) throw new Error("Error al crear categoría");
  return res.json();
};
```
