## Context

Proyecto desde cero. No hay código existente. Se necesita establecer la estructura de carpetas, configuración de herramientas y andamiaje base que todos los changes posteriores van a extender. El stack está fijo por el TP: FastAPI en el backend, React + TypeScript + Vite en el frontend.

## Goals / Non-Goals

**Goals:**
- Crear `backend/` con Python virtual env, dependencias, config SQLAlchemy, BaseRepository/BaseUoW genéricos y main.py con CORS listo
- Crear `frontend/` con Vite + React + TS, Tailwind CSS, TanStack Query Provider, React Router DOM y estructura de carpetas canónica (`pages/`, `components/`, `types/`)
- El proyecto debe arrancar (`fastapi dev` y `pnpm dev`) sin errores al final de este change
- `App.tsx` ya enruta a `/categories`, `/products`, `/ingredients` con placeholders

**Non-Goals:**
- Implementar ningún CRUD real (eso es C-03 a C-12)
- Configurar base de datos con tablas (eso es C-02)
- Tests (eso empieza en C-03)
- Deploy o CI/CD

## Decisions

### D-01: Estructura de carpetas separadas `backend/` y `frontend/`
**Rationale**: El TP pide entregar dos zips separados. Tenerlos en carpetas hermanas en la raíz simplifica la entrega. Alternativa descartada: monorepo con workspaces (innecesario para un TP académico).

### D-02: SQLite con `DATABASE_URL` en `.env`
**Rationale**: Confirmado por el estudiante. El `DATABASE_URL` en `.env` permite cambiar a PostgreSQL en el futuro sin tocar código. El `database.py` usa `create_engine(settings.DATABASE_URL)` para que el cambio sea transparente.

### D-03: `BaseRepository[T]` y `BaseUoW` genéricos en `core/`
**Rationale**: El patrón requerido por el TP (Models-Schemas-Repository-UoW-Service-Router) necesita una base reutilizable. Cada módulo extiende estas clases base. Evita duplicación del boilerplate de sesión SQLAlchemy en cada módulo.

### D-04: TanStack Query Provider envuelve toda la app desde `main.tsx`
**Rationale**: `QueryClient` debe ser singleton. Crearlo en `main.tsx` y wrappear `<App>` con `<QueryClientProvider>` es el patrón canónico. No se crea en `App.tsx` para no mezclar preocupaciones.

### D-05: `src/types/index.ts` como único archivo de tipos de dominio
**Rationale**: Regla dura del proyecto. Centraliza todas las interfaces TypeScript (`Categoria`, `Producto`, `Ingrediente`, `Pedido`, `DetallePedido`) y facilita el import en todos los componentes.

## Risks / Trade-offs

- **[Risk] Versión de Tailwind CSS v4 vs v3** → La skill `tailwind` usa v4 (sintaxis diferente). Verificar que la versión instalada coincida con las clases usadas. Mitigation: instalar `tailwindcss@latest` y no mezclar sintaxis v3.
- **[Risk] Compatibilidad TanStack Query v5** → La API de v5 es diferente de v4 (no más `isLoading`, `data` puede ser `undefined`). Mitigation: usar siempre `@tanstack/react-query@latest` y verificar con los docs de v5.
- **[Risk] CORS bloqueado en desarrollo** → Si el origen del frontend no coincide exactamente con `allow_origins`. Mitigation: usar `["http://localhost:5173"]` y NO usar `["*"]` (regla de buenas prácticas).
