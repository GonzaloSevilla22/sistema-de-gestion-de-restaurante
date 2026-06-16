## 1. Backend — Estructura y entorno

- [x] 1.1 Crear carpeta `backend/` en la raíz del proyecto
- [x] 1.2 Crear y activar entorno virtual: `python -m venv .venv` dentro de `backend/`
- [x] 1.3 Crear `backend/requirements.txt` con: `fastapi[standard]`, `sqlalchemy`, `pydantic-settings`, `python-dotenv`
- [x] 1.4 Instalar dependencias: `pip install -r requirements.txt` (con `.venv` activado)
- [x] 1.5 Crear `backend/.env` con `DATABASE_URL=sqlite:///./app.db`

## 2. Backend — Core (config, database, base genérica)

- [x] 2.1 Crear `backend/app/__init__.py` y `backend/app/core/__init__.py` (archivos vacíos)
- [x] 2.2 Crear `backend/app/core/config.py` con clase `Settings(BaseSettings)` que lee `DATABASE_URL` del `.env`
- [x] 2.3 Crear `backend/app/core/database.py` con `engine`, `SessionLocal` y `Base = declarative_base()`
- [x] 2.4 Crear `backend/app/core/repository.py` con `BaseRepository[T]` genérico: métodos `get_all()`, `get_by_id(id)`, `add(entity)`, `update(entity)`, `delete(id)`
- [x] 2.5 Crear `backend/app/core/unit_of_work.py` con `BaseUoW` como context manager de sesión SQLAlchemy

## 3. Backend — main.py y health check

- [x] 3.1 Crear `backend/app/modules/__init__.py` y `backend/app/modules/health/__init__.py`
- [x] 3.2 Crear `backend/app/modules/health/router.py` con `GET /health` → `{"status": "ok"}`
- [x] 3.3 Crear `backend/main.py` con: `FastAPI()`, middleware `CORSMiddleware` (origin: `http://localhost:5173`), incluir el router de health
- [x] 3.4 Verificar: `python -m fastapi dev main.py` arranca en `localhost:8000` sin errores
- [x] 3.5 Verificar: `GET http://localhost:8000/health` responde `{"status": "ok"}`

## 4. Frontend — Inicialización con Vite

- [x] 4.1 Desde la raíz del proyecto, crear el frontend: `pnpm create vite frontend -- --template react-ts`
- [x] 4.2 Entrar a `frontend/` e instalar dependencias base: `pnpm install`
- [x] 4.3 Verificar que `pnpm dev` levanta en `localhost:5173` sin errores

## 5. Frontend — Dependencias del TP

- [x] 5.1 Instalar TanStack Query: `pnpm add @tanstack/react-query`
- [x] 5.2 Instalar TanStack Form: `pnpm add @tanstack/react-form`
- [x] 5.3 Instalar TanStack Table: `pnpm add @tanstack/react-table`
- [x] 5.4 Instalar React Router DOM: `pnpm add react-router-dom`
- [x] 5.5 Instalar Tailwind CSS: `pnpm add tailwindcss @tailwindcss/vite` y configurar en `vite.config.ts`
- [x] 5.6 Crear `frontend/src/index.css` con `@import "tailwindcss";` (sintaxis v4)

## 6. Frontend — Tipos TypeScript centralizados

- [x] 6.1 Crear `frontend/src/types/index.ts` con las interfaces de dominio:
  - `Categoria`, `CategoriaCreate`
  - `Producto`, `ProductoCreate`
  - `Ingrediente`, `IngredienteCreate`
  - `Pedido`, `PedidoCreate`
  - `DetallePedido`, `DetallePedidoCreate`

## 7. Frontend — Estructura de carpetas y componentes base

- [x] 7.1 Crear carpetas vacías con `.gitkeep` o archivos placeholder: `frontend/src/pages/`, `frontend/src/components/`
- [x] 7.2 Crear `frontend/src/pages/CategoriesPage.tsx` — placeholder: `<div>Categorías (en construcción)</div>`
- [x] 7.3 Crear `frontend/src/pages/ProductsPage.tsx` — placeholder: `<div>Productos (en construcción)</div>`
- [x] 7.4 Crear `frontend/src/pages/IngredientsPage.tsx` — placeholder: `<div>Ingredientes (en construcción)</div>`
- [x] 7.5 Crear `frontend/src/components/Navbar.tsx` con `<Link>` de React Router a `/categories`, `/products`, `/ingredients`

## 8. Frontend — App.tsx y main.tsx

- [x] 8.1 Reescribir `frontend/src/App.tsx`: solo `<BrowserRouter>` + `<Navbar>` + `<Routes>` con las 3 rutas. Sin hooks de lógica.
- [x] 8.2 Reescribir `frontend/src/main.tsx`: crear `QueryClient`, wrappear `<App>` con `<QueryClientProvider client={queryClient}>`

## 9. Verificación final

- [x] 9.1 Ejecutar `pnpm tsc --noEmit` desde `frontend/` — debe terminar sin errores TypeScript
- [x] 9.2 Verificar navegación en el browser: `/categories`, `/products`, `/ingredients` muestran sus placeholders
- [x] 9.3 Verificar que el Navbar muestra los 3 links y la navegación funciona
- [x] 9.4 Verificar que tanto el backend (`localhost:8000`) como el frontend (`localhost:5173`) corren simultáneamente sin conflictos
