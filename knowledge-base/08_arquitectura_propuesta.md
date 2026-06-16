# 08 — Arquitectura Propuesta

## Backend — estructura de directorios

```
backend/
├── app/
│   ├── core/
│   │   ├── config.py          # Configuración (Settings con pydantic-settings)
│   │   ├── database.py        # Engine SQLAlchemy, SessionLocal, Base
│   │   ├── repository.py      # BaseRepository[T] genérico
│   │   └── unit_of_work.py    # BaseUoW con context manager de sesión
│   │
│   └── modules/
│       ├── health/
│       │   └── router.py      # GET /health
│       ├── categorias/
│       │   ├── models.py
│       │   ├── schemas.py
│       │   ├── repository.py
│       │   ├── unit_of_work.py
│       │   ├── service.py
│       │   └── router.py
│       ├── productos/          # misma estructura
│       ├── ingredientes/       # misma estructura
│       ├── pedidos/            # misma estructura
│       └── detalle_pedido/     # misma estructura
│
├── .env                        # DATABASE_URL, etc.
├── main.py                     # FastAPI app, CORS, routers incluidos
├── requirements.txt
└── seed.py                     # Datos iniciales opcionales
```

## Frontend — estructura de directorios

```
frontend/
├── src/
│   ├── components/
│   │   ├── categorias/
│   │   │   ├── CategoriaList.tsx
│   │   │   └── CategoriaModal.tsx
│   │   ├── productos/
│   │   │   ├── ProductoList.tsx
│   │   │   └── ProductoModal.tsx
│   │   ├── ingredientes/
│   │   │   ├── IngredienteList.tsx
│   │   │   └── IngredienteModal.tsx
│   │   └── Navbar.tsx
│   │
│   ├── pages/
│   │   ├── CategoriesPage.tsx
│   │   ├── ProductsPage.tsx
│   │   └── IngredientsPage.tsx
│   │
│   ├── types/
│   │   └── index.ts           # interfaces: Categoria, Producto, Ingrediente, Pedido, DetallePedido
│   │
│   ├── App.tsx                # solo routing + Navbar
│   └── main.tsx               # ReactDOM.render
│
├── index.html
├── tailwind.config.js
├── tsconfig.json
├── vite.config.ts
└── package.json
```

## Patrones de arquitectura

### Backend: capas por módulo

```
Router (HTTP) → Service (lógica) → UoW (transacción) → Repository (DB) → Model (ORM)
                                ↑
                            Schema (Pydantic) — validación entrada/salida
```

### Frontend: Page como contenedor de lógica

```
<XxxPage>
  ├── useQuery(fetchXxx)         ← datos remotos
  ├── useMutation(createXxx)     ← mutaciones POST
  ├── useMutation(updateXxx)     ← mutaciones PUT
  ├── useMutation(deleteXxx)     ← mutaciones DELETE
  ├── useState(isModalOpen)      ← control del modal
  ├── useState(selectedItem)     ← ítem en edición
  ├── <XxxList table={...} />    ← componente puro de presentación
  └── <XxxModal open={...} />    ← componente puro de formulario
```

## Configuración CORS (backend)

```python
# main.py
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## Variables de entorno (.env)

```
DATABASE_URL=sqlite:///./app.db
# o
DATABASE_URL=postgresql://user:password@localhost:5432/tp5_db
```

## Convenciones de naming

| Capa | Convención |
|------|-----------|
| Modelos SQLAlchemy | PascalCase singular: `Categoria`, `Producto` |
| Tablas DB | snake_case plural: `categorias`, `productos` |
| Schemas Pydantic | `CategoriaCreate`, `CategoriaUpdate`, `CategoriaResponse` |
| Endpoints | kebab-case plural: `/categorias`, `/productos` |
| Componentes React | PascalCase: `CategoriaList`, `ProductoModal` |
| Tipos TS | PascalCase: `Categoria`, `CategoriaCreate` |
| Archivos TS/TSX | PascalCase para componentes, camelCase para utilidades |
