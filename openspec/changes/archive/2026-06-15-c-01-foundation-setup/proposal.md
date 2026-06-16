## Why

El proyecto parte desde cero. Antes de poder implementar cualquier CRUD necesitamos la estructura de carpetas, los archivos de configuración base y las herramientas instaladas tanto en el backend (Python/FastAPI) como en el frontend (React/TypeScript/Vite), de modo que todos los changes posteriores tengan un punto de partida reproducible y consistente.

## What Changes

- Crear la carpeta raíz `backend/` con entorno virtual Python (`.venv`), `requirements.txt` y `main.py` esqueleto con CORS configurado
- Crear la carpeta raíz `frontend/` inicializada con Vite + React + TypeScript via `pnpm`
- Instalar y configurar Tailwind CSS en el frontend
- Instalar TanStack Query, TanStack Form, TanStack Table y React Router DOM en el frontend
- Crear `src/types/index.ts` con las interfaces TypeScript de dominio (vacías por ahora, listos los shapes)
- Crear `src/App.tsx` con la estructura de routing básica (sin páginas reales aún)
- Crear `src/components/Navbar.tsx` básico con los tres links de navegación
- Crear `backend/.env` con `DATABASE_URL=sqlite:///./app.db`
- Crear `backend/app/core/` con `config.py`, `database.py`, `repository.py`, `unit_of_work.py` (base genérica)

## Capabilities

### New Capabilities

- `backend-foundation`: Estructura base del backend FastAPI — entorno virtual, dependencias, config, database engine, BaseRepository y BaseUoW genéricos, main.py con CORS.
- `frontend-foundation`: Proyecto Vite + React + TypeScript inicializado con pnpm — Tailwind CSS, TanStack Query Provider, React Router DOM, estructura de carpetas (`pages/`, `components/`, `types/`), App.tsx de routing y Navbar.

### Modified Capabilities

## Impact

- Se crean dos proyectos nuevos: `backend/` y `frontend/` en la raíz del TP
- No hay código existente impactado (proyecto desde cero)
- Dependencias backend: `fastapi`, `uvicorn`, `sqlalchemy`, `pydantic`, `python-dotenv`, `alembic` (opcional)
- Dependencias frontend: `react`, `typescript`, `vite`, `tailwindcss`, `@tanstack/react-query`, `@tanstack/react-form`, `@tanstack/react-table`, `react-router-dom`
