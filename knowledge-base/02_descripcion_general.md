# 02 — Descripción General

## Stack tecnológico

### Backend
| Tecnología | Rol |
|-----------|-----|
| Python | Lenguaje principal del backend |
| FastAPI | Framework REST de alto rendimiento |
| Pydantic | Validación de schemas y tipado estricto |
| SQLAlchemy (asumido) | ORM para persistencia (patrón Repository/UoW) |
| SQLite / PostgreSQL | Base de datos (no especificada en el TP — se asume SQLite para desarrollo local) |
| python-dotenv | Manejo de variables de entorno (.env) |

### Frontend
| Tecnología | Rol |
|-----------|-----|
| React 18+ | Biblioteca de UI con componentes reutilizables |
| TypeScript | Tipado estático sobre JavaScript |
| Vite | Build tool moderno (reemplaza CRA) |
| Tailwind CSS | Estilos utilitarios aplicados en JSX |
| TanStack Form | Formularios fuertemente tipados |
| TanStack Table | Manejo de tablas con sorting, filtering |
| React Router DOM | Routing del lado del cliente (SPA) |
| fetch nativo | Consumo de la API REST (no axios) |

## Arquitectura general

```
┌────────────────────────────┐       HTTP/REST       ┌──────────────────────────┐
│  Frontend (React + TS)     │ ◄──────────────────── │  Backend (FastAPI)       │
│  localhost:5173            │ ──────────────────────►│  localhost:8000          │
│                            │        CORS           │                          │
│  pages/                    │                       │  app/                    │
│   ├─ CategoriesPage.tsx    │                       │  ├─ core/               │
│   ├─ ProductsPage.tsx      │                       │  │   ├─ database.py     │
│   └─ IngredientsPage.tsx   │                       │  │   ├─ repository.py   │
│                            │                       │  │   └─ unit_of_work.py │
│  components/               │                       │  └─ modules/            │
│  types/                    │                       │      ├─ categorias/     │
│  App.tsx (routing only)    │                       │      ├─ productos/      │
│  Navbar.tsx                │                       │      ├─ ingredientes/   │
└────────────────────────────┘                       │      ├─ pedidos/        │
                                                     │      └─ detalle_pedido/ │
                                                     └──────────────────────────┘
```

## Arquitectura del backend (patrón capas)

```
Router → Service → UnitOfWork → Repository → Model (ORM)
                                          ↓
                                     Database (SQLite/PostgreSQL)
```

Cada módulo tiene su propia capa: `models.py → schemas.py → repository.py → unit_of_work.py → service.py → router.py`

## Integraciones externas

Ninguna — es un sistema autocontenido para uso local/académico.

## Puertos de desarrollo

- Backend: `http://localhost:8000`
- Frontend: `http://localhost:5173`
- Docs API: `http://localhost:8000/docs` (generado automáticamente por FastAPI)
