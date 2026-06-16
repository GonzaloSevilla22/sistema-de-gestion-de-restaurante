# CHANGES — Secuencia de Implementación

> Índice canónico de todos los changes del proyecto **TP5 — Sistema de Gestión de Catálogo (UTN Programación IV)**.
> Cada change es atómico: un agente puede implementarlo en una sesión (~4-6 horas).
> **Leer este archivo antes de ejecutar cualquier `/opsx:propose`.**

---

## Cómo usar este documento

1. **Identificar el próximo change** a implementar usando el árbol de dependencias.
2. **Leer los archivos de KB** listados en "Leer antes" para ese change.
3. **Ejecutar** `/opsx:propose C-NN-nombre-del-change` para generar el proposal + tasks.
4. **Implementar** con `/opsx:apply C-NN-nombre-del-change`.
5. **Archivar** con `/opsx:archive C-NN-nombre-del-change` y marcar `[x]` el checkbox.

---

## Árbol de dependencias

```
C-01 foundation-setup
└── C-02 backend-core-infrastructure
    ├── C-03 backend-categorias
    │   ├── C-05 backend-productos          (también requiere C-03)
    │   │   └── C-08 backend-detalle-pedido (también requiere C-07)
    │   ├── C-07 backend-pedidos
    │   │   └── C-08 backend-detalle-pedido
    │   └── C-09 frontend-setup
    │       ├── C-10 frontend-categorias    (también requiere C-03)
    │       ├── C-11 frontend-productos     (también requiere C-05)
    │       └── C-12 frontend-ingredientes  (también requiere C-06)
    ├── C-04 backend-ingredientes
    │   └── C-12 frontend-ingredientes
    └── C-06 backend-ingredientes           (alias de C-04 en grafo)
```

> **Nota**: El árbol usa nombres lógicos; los IDs canónicos son C-01..C-12 abajo.

### Paralelismo por fase

```
GATE 0: Inicio del proyecto
  → C-01 foundation-setup                         [Agente A]

GATE 1: C-01 ✓                                    ← ÚNICO GATE DE ARRANQUE
  → C-02 backend-core-infrastructure              [Agente A]

GATE 2: C-02 ✓                                    ← PRIMER FORK
  → C-03 backend-categorias                       [Agente A]
  → C-04 backend-ingredientes                     [Agente B]
  → C-09 frontend-setup                           [Agente C]

GATE 3: C-03 ✓ y C-09 ✓                          ← SEGUNDO FORK
  → C-05 backend-productos                        [Agente A]
  → C-07 backend-pedidos                          [Agente B]
  → C-10 frontend-categorias                      [Agente C — si C-03 ✓]

GATE 4: C-05 ✓ y C-04 ✓
  → C-06 rest-client-demos                        [Agente A — si C-07 ✓]
  → C-11 frontend-productos                       [Agente B — si C-05 ✓]
  → C-12 frontend-ingredientes                    [Agente C — si C-04 ✓]

GATE 5: C-05 ✓ y C-07 ✓
  → C-08 backend-detalle-pedido                   [Agente A]

GATE 6: C-08 ✓
  → C-06 rest-client-demos (extensión a detalle)  [Agente A]
```

### Camino crítico (7 changes — mínimo irreducible)

```
C-01 → C-02 → C-03 → C-05 → C-07 → C-08 → C-06*
```

> *`C-06` (REST Client) es el último entregable de la parte backend-only del TP.
> El camino crítico del frontend pasa por: `C-01 → C-02 → C-03 → C-09 → C-10 → C-11`.

### Plan óptimo con 3 agentes

| Paso | Agente A (Backend Core) | Agente B (Backend Aux) | Agente C (Frontend) |
|------|------------------------|------------------------|---------------------|
| 1 | C-01 foundation-setup | — | — |
| 2 | C-02 backend-core-infrastructure | — | — |
| 3 | C-03 backend-categorias | C-04 backend-ingredientes | C-09 frontend-setup |
| 4 | C-05 backend-productos | C-07 backend-pedidos | C-10 frontend-categorias |
| 5 | C-08 backend-detalle-pedido | C-11 frontend-productos | C-12 frontend-ingredientes |
| 6 | C-06 rest-client-demos | — | — |

---

## FASE 1 — Fundación e Infraestructura

> C-01 y C-02 son puramente secuenciales. Nada más puede avanzar hasta que estén completos.

### [C-01] `foundation-setup`
- **Estado**: `[x]` archivado
- **Scope**:
  - Crear estructura de directorios `backend/` y `frontend/` en la raíz del proyecto
  - Backend: inicializar entorno virtual Python (`python -m venv .venv`), crear `requirements.txt` con `fastapi`, `uvicorn`, `sqlalchemy`, `pydantic`, `pydantic-settings`, `python-dotenv`, `httpx`
  - Frontend: scaffolding Vite + React + TypeScript (`pnpm create vite frontend --template react-ts`), instalar `tailwindcss`, `@tanstack/react-query`, `@tanstack/react-form`, `@tanstack/react-table`, `react-router-dom`
  - Configurar `tailwind.config.js` y `postcss.config.js`
  - Crear `backend/.env` con `DATABASE_URL=sqlite:///./app.db`
  - Verificar que `pnpm dev` y `python -m fastapi dev main.py` arrancan sin errores
- **Dependencias**: ninguna
- **Governance**: BAJO
- **Leer antes**:
  - `knowledge-base/08_arquitectura_propuesta.md` §Backend — estructura de directorios
  - `knowledge-base/08_arquitectura_propuesta.md` §Frontend — estructura de directorios
  - `knowledge-base/05_reglas_de_negocio.md` (RN-10, RN-15, RN-17..RN-19)

---

### [C-02] `backend-core-infrastructure`
- **Estado**: `[x]` archivado
- **Scope**:
  - `backend/app/core/config.py` — clase `Settings` con `pydantic-settings` leyendo `DATABASE_URL` desde `.env`
  - `backend/app/core/database.py` — `engine`, `SessionLocal`, `Base` (SQLAlchemy declarativa), función `get_db()` como dependency FastAPI
  - `backend/app/core/repository.py` — `BaseRepository[T]` genérico con métodos `get_all()`, `get_by_id()`, `add()`, `update()`, `delete()`
  - `backend/app/core/unit_of_work.py` — `BaseUoW` con context manager (`__enter__`/`__exit__`), manejo de commit/rollback
  - `backend/main.py` — instancia `FastAPI`, CORS con `allow_origins=["http://localhost:5173"]`, include de router `/health`
  - `backend/app/modules/health/router.py` — `GET /health` que retorna `{"status": "ok"}`
  - Verificar: `GET http://localhost:8000/health` devuelve 200
- **Dependencias**: `C-01`
- **Governance**: CRITICO (todo el dominio depende de esta capa)
- **Leer antes**:
  - `knowledge-base/08_arquitectura_propuesta.md` §Patrones de arquitectura
  - `knowledge-base/08_arquitectura_propuesta.md` §Configuración CORS
  - `knowledge-base/05_reglas_de_negocio.md` (RN-11, RN-12, RN-16)

---

## FASE 2 — Módulos Backend (CRUD por entidad)

> C-03 y C-04 pueden ejecutarse en paralelo (Agente A y B). C-09 también puede iniciar en paralelo (Agente C).

### [C-03] `backend-categorias`
- **Estado**: `[x]` archivado
- **Scope**:
  - `backend/app/modules/categorias/models.py` — modelo `Categoria` (id, nombre, descripcion), `Base.metadata.create_all()`
  - `backend/app/modules/categorias/schemas.py` — `CategoriaCreate`, `CategoriaUpdate`, `CategoriaResponse`
  - `backend/app/modules/categorias/repository.py` — `CategoriaRepository(BaseRepository[Categoria])`
  - `backend/app/modules/categorias/unit_of_work.py` — `CategoriaUoW(BaseUoW)`
  - `backend/app/modules/categorias/service.py` — `CategoriaService` con métodos `listar()`, `obtener(id)`, `crear(data)`, `actualizar(id, data)`, `eliminar(id)`
  - `backend/app/modules/categorias/router.py` — `GET /categorias`, `GET /categorias/{id}`, `POST /categorias`, `PUT /categorias/{id}`, `DELETE /categorias/{id}`
  - Registrar router en `main.py`
  - Tests: CRUD completo via `http://localhost:8000/docs`
- **Dependencias**: `C-02`
- **Governance**: MEDIO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md` §Categoria
  - `knowledge-base/06_funcionalidades.md` §Épica 1
  - `knowledge-base/08_arquitectura_propuesta.md` §Patrones de arquitectura
  - `knowledge-base/08_arquitectura_propuesta.md` §Convenciones de naming

---

### [C-04] `backend-ingredientes`
- **Estado**: `[x]` archivado
- **Scope**:
  - `backend/app/modules/ingredientes/models.py` — modelo `Ingrediente` (id, nombre, unidad, stock)
  - `backend/app/modules/ingredientes/schemas.py` — `IngredienteCreate`, `IngredienteUpdate`, `IngredienteResponse`
  - `backend/app/modules/ingredientes/repository.py`, `unit_of_work.py`, `service.py`, `router.py` — misma arquitectura que `categorias`
  - Endpoints: `GET /ingredientes`, `GET /ingredientes/{id}`, `POST /ingredientes`, `PUT /ingredientes/{id}`, `DELETE /ingredientes/{id}`
  - Registrar router en `main.py`
  - Seed data: Harina/kg/50, Tomate/kg/20, Queso/kg/10
- **Dependencias**: `C-02`
- **Governance**: BAJO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md` §Ingrediente
  - `knowledge-base/06_funcionalidades.md` §Épica 3
  - `knowledge-base/10_preguntas_abiertas.md` §PA-05 (relación con Producto — actualmente standalone)

---

### [C-05] `backend-productos`
- **Estado**: `[x]` archivado
- **Scope**:
  - `backend/app/modules/productos/models.py` — modelo `Producto` (id, nombre, descripcion, precio, categoria_id FK → categorias.id)
  - `backend/app/modules/productos/schemas.py` — `ProductoCreate`, `ProductoUpdate`, `ProductoResponse` (incluye `categoria_id`)
  - `backend/app/modules/productos/repository.py`, `unit_of_work.py`, `service.py`, `router.py`
  - Endpoints: `GET /productos`, `GET /productos/{id}`, `POST /productos`, `PUT /productos/{id}`, `DELETE /productos/{id}`
  - Relación ORM: `Producto.categoria = relationship("Categoria", back_populates="productos")`; `Categoria.productos = relationship("Producto", back_populates="categoria")`
  - `ProductoResponse` incluye `categoria: CategoriaResponse` (eager load o joinedload)
  - Registrar router en `main.py`
- **Dependencias**: `C-03`
- **Governance**: MEDIO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md` §Producto y §ERD
  - `knowledge-base/06_funcionalidades.md` §Épica 2
  - `knowledge-base/08_arquitectura_propuesta.md` §Convenciones de naming

---

### [C-07] `backend-pedidos`
- **Estado**: `[x]` archivado
- **Scope**:
  - `backend/app/modules/pedidos/models.py` — modelo `Pedido` (id, fecha default=now, estado: str, total: float)
  - `backend/app/modules/pedidos/schemas.py` — `PedidoCreate`, `PedidoUpdate`, `PedidoResponse`
  - `backend/app/modules/pedidos/repository.py`, `unit_of_work.py`, `service.py`, `router.py`
  - Endpoints: `GET /pedidos`, `GET /pedidos/{id}`, `POST /pedidos`, `PUT /pedidos/{id}`, `DELETE /pedidos/{id}`
  - Estados válidos de `Pedido.estado`: `"pendiente"`, `"confirmado"`, `"entregado"`, `"cancelado"`
  - Registrar router en `main.py`
- **Dependencias**: `C-03`
- **Governance**: MEDIO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md` §Pedido
  - `knowledge-base/06_funcionalidades.md` §Épica 5
  - `knowledge-base/07_flujos_principales.md` §Flujo 4
  - `knowledge-base/10_preguntas_abiertas.md` §PA-01 (modelo de Ventas/Pagos — asumir solo Pedido/DetallePedido)

---

### [C-08] `backend-detalle-pedido`
- **Estado**: `[x]` archivado
- **Scope**:
  - `backend/app/modules/detalle_pedido/models.py` — modelo `DetallePedido` (id, pedido_id FK → pedidos.id, producto_id FK → productos.id, cantidad, precio_unitario, subtotal=cantidad*precio_unitario)
  - `backend/app/modules/detalle_pedido/schemas.py` — `DetallePedidoCreate`, `DetallePedidoUpdate`, `DetallePedidoResponse`
  - `backend/app/modules/detalle_pedido/repository.py`, `unit_of_work.py`, `service.py`, `router.py`
  - Endpoints: `GET /detalle-pedido`, `GET /detalle-pedido/{id}`, `POST /detalle-pedido`, `PUT /detalle-pedido/{id}`, `DELETE /detalle-pedido/{id}`
  - `subtotal` calculado automáticamente en `service.crear()` como `cantidad * precio_unitario`
  - Relaciones ORM: `DetallePedido → Pedido` y `DetallePedido → Producto`
  - Registrar router en `main.py`
- **Dependencias**: `C-05`, `C-07`
- **Governance**: MEDIO
- **Leer antes**:
  - `knowledge-base/04_modelo_de_datos.md` §DetallePedido y §ERD
  - `knowledge-base/06_funcionalidades.md` §Épica 5 (F-25)
  - `knowledge-base/07_flujos_principales.md` §Flujo 4

---

### [C-06] `rest-client-demos`
- **Estado**: `[x]` archivado
- **Scope**:
  - Crear `backend/requests.http` (compatible con VS Code REST Client)
  - Sección `### Pedidos`: `GET /pedidos`, `POST /pedidos`, `PUT /pedidos/{id}`, `DELETE /pedidos/{id}`
  - Sección `### DetallePedido`: `GET /detalle-pedido`, `POST /detalle-pedido`, `PUT /detalle-pedido/{id}`, `DELETE /detalle-pedido/{id}`
  - Cada request incluye headers `Content-Type: application/json` y body de ejemplo
  - Flujo encadenado documentado: crear pedido → agregar detalle → consultar pedido con detalle
  - Verificar que todos los requests retornan 2xx contra el servidor local
- **Dependencias**: `C-08`
- **Governance**: BAJO
- **Leer antes**:
  - `knowledge-base/06_funcionalidades.md` §Épica 5 (F-26)
  - `knowledge-base/07_flujos_principales.md` §Flujo 4

---

## FASE 3 — Frontend (SPA React + TypeScript)

> C-09 puede iniciarse en paralelo con C-03/C-04 (no depende de módulos de negocio). C-10/C-11/C-12 requieren sus respectivos backends listos.

### [C-09] `frontend-setup`
- **Estado**: `[x]` archivado
- **Scope**:
  - `frontend/src/types/index.ts` — interfaces: `Categoria`, `CategoriaCreate`, `Producto`, `ProductoCreate`, `Ingrediente`, `IngredienteCreate`, `Pedido`, `PedidoCreate`, `DetallePedido`, `DetallePedidoCreate`
  - `frontend/src/App.tsx` — solo routing: `<BrowserRouter>`, `<Navbar>`, `<Routes>` con rutas `/`, `/categories`, `/products`, `/ingredients`; redirigir `/` → `/categories`
  - `frontend/src/components/Navbar.tsx` — links a `/categories`, `/products`, `/ingredients` con Tailwind
  - `frontend/src/pages/CategoriesPage.tsx`, `ProductsPage.tsx`, `IngredientsPage.tsx` — stubs vacíos (solo `<div>`)
  - `QueryClientProvider` wrapping `<App>` en `main.tsx`
  - Verificar: `pnpm dev` sin errores de TS, navegación entre rutas funciona
- **Dependencias**: `C-01`
- **Governance**: BAJO
- **Leer antes**:
  - `knowledge-base/08_arquitectura_propuesta.md` §Frontend — estructura de directorios
  - `knowledge-base/05_reglas_de_negocio.md` (RN-01..RN-10)
  - `knowledge-base/07_flujos_principales.md` §Flujo 5

---

### [C-10] `frontend-categorias`
- **Estado**: `[x]` archivado
- **Scope**:
  - `frontend/src/components/categorias/CategoriaList.tsx` — tabla TanStack Table con columnas: nombre, descripcion, acciones (Editar, Eliminar)
  - `frontend/src/components/categorias/CategoriaModal.tsx` — modal con TanStack Form, campos: nombre (required), descripcion (optional); modo crear y editar (pre-poblado)
  - `frontend/src/pages/CategoriesPage.tsx` — implementación completa: `useQuery(fetchCategorias)`, `useMutation(createCategoria)`, `useMutation(updateCategoria)`, `useMutation(deleteCategoria)`, `useState(isModalOpen)`, `useState(selectedCategoria)`, invalidación de caché post-mutación
  - Fetch functions en la misma page (fetch nativo, sin axios): `GET http://localhost:8000/categorias`, `POST`, `PUT`, `DELETE`
  - Modal se cierra en save exitoso o click en cancelar / fuera del modal
  - Sin errores de TypeScript
- **Dependencias**: `C-09`, `C-03`
- **Governance**: BAJO
- **Leer antes**:
  - `knowledge-base/06_funcionalidades.md` §Épica 1 y §Épica 4
  - `knowledge-base/07_flujos_principales.md` §Flujo 1
  - `knowledge-base/05_reglas_de_negocio.md` (RN-02, RN-04..RN-08)
  - `knowledge-base/08_arquitectura_propuesta.md` §Frontend — Page como contenedor

---

### [C-11] `frontend-productos`
- **Estado**: `[x]` archivado
- **Scope**:
  - `frontend/src/components/productos/ProductoList.tsx` — tabla TanStack Table con columnas: nombre, precio, categoría (nombre), acciones
  - `frontend/src/components/productos/ProductoModal.tsx` — TanStack Form con campos: nombre (required), descripcion, precio (required, number), categoria_id (select con `useQuery(fetchCategorias)`)
  - `frontend/src/pages/ProductsPage.tsx` — implementación completa con `useQuery`, `useMutation` x3, modal state; el select de categorías carga desde `GET /categorias`
  - Fetch functions: `GET /productos`, `POST`, `PUT`, `DELETE`
  - Sin errores de TypeScript; `precio` tipado como `number`
- **Dependencias**: `C-09`, `C-05`
- **Governance**: BAJO
- **Leer antes**:
  - `knowledge-base/06_funcionalidades.md` §Épica 2 y §Épica 4
  - `knowledge-base/07_flujos_principales.md` §Flujo 2
  - `knowledge-base/04_modelo_de_datos.md` §Producto
  - `knowledge-base/05_reglas_de_negocio.md` (RN-06, RN-07, RN-08)

---

### [C-12] `frontend-ingredientes`
- **Estado**: `[x]` archivado
- **Scope**:
  - `frontend/src/components/ingredientes/IngredienteList.tsx` — tabla TanStack Table con columnas: nombre, unidad, stock, acciones
  - `frontend/src/components/ingredientes/IngredienteModal.tsx` — TanStack Form con campos: nombre (required), unidad (required), stock (optional, number)
  - `frontend/src/pages/IngredientsPage.tsx` — implementación completa con `useQuery`, `useMutation` x3, modal state
  - Fetch functions: `GET /ingredientes`, `POST`, `PUT`, `DELETE`
  - Sin errores de TypeScript; `stock` tipado como `number | null`
- **Dependencias**: `C-09`, `C-04`
- **Governance**: BAJO
- **Leer antes**:
  - `knowledge-base/06_funcionalidades.md` §Épica 3 y §Épica 4
  - `knowledge-base/07_flujos_principales.md` §Flujo 3
  - `knowledge-base/04_modelo_de_datos.md` §Ingrediente
  - `knowledge-base/05_reglas_de_negocio.md` (RN-06, RN-07)

---

## Tabla resumen

| ID | Change | Fase | Governance | Deps | Estado |
|----|--------|------|------------|------|--------|
| C-01 | `foundation-setup` | 1 | BAJO | — | `[x]` |
| C-02 | `backend-core-infrastructure` | 1 | CRITICO | C-01 | `[x]` |
| C-03 | `backend-categorias` | 2 | MEDIO | C-02 | `[x]` |
| C-04 | `backend-ingredientes` | 2 | BAJO | C-02 | `[x]` |
| C-05 | `backend-productos` | 2 | MEDIO | C-03 | `[x]` |
| C-06 | `rest-client-demos` | 2 | BAJO | C-08 | `[x]` |
| C-07 | `backend-pedidos` | 2 | MEDIO | C-03 | `[x]` |
| C-08 | `backend-detalle-pedido` | 2 | MEDIO | C-05, C-07 | `[x]` |
| C-09 | `frontend-setup` | 3 | BAJO | C-01 | `[x]` |
| C-10 | `frontend-categorias` | 3 | BAJO | C-09, C-03 | `[x]` |
| C-11 | `frontend-productos` | 3 | BAJO | C-09, C-05 | `[x]` |
| C-12 | `frontend-ingredientes` | 3 | BAJO | C-09, C-04 | `[x]` |

---

> **Primer change recomendado**: `C-01` (`foundation-setup`)
>
> Para arrancar: `/opsx:propose C-01-foundation-setup`
