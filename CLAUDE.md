# TP5 — Instrucciones para Agentes
**Sistema de Gestión de Catálogo · UTN Programación IV · TP Integrador Unidad 5**

> Reglas globales ya definidas en `~/.claude/CLAUDE.md` (orquestador OPSX, governance, TDD, engram, delegation rules): el proyecto las hereda. Acá viven solo las reglas **específicas de este proyecto** + las universales que el global no cubra.

---

## Stack Tecnológico

### Backend
| Tecnología | Rol |
|-----------|-----|
| Python | Lenguaje principal del backend |
| FastAPI | Framework REST de alto rendimiento |
| Pydantic | Validación de schemas y tipado estricto |
| SQLAlchemy | ORM para persistencia (patrón Repository/UoW) |
| SQLite | Base de datos (archivo local, dev académico) |
| python-dotenv | Manejo de variables de entorno (.env) |

### Frontend
| Tecnología | Rol |
|-----------|-----|
| React 18+ | Biblioteca de UI con componentes reutilizables |
| TypeScript | Tipado estático sobre JavaScript |
| Vite | Build tool (reemplaza CRA) |
| Tailwind CSS | Estilos utilitarios aplicados en JSX |
| TanStack Query | useQuery / useMutation — gestión de estado del servidor |
| TanStack Form | Formularios fuertemente tipados |
| TanStack Table | Tablas con sorting y filtering |
| React Router DOM | Routing SPA del lado del cliente |
| fetch nativo | Consumo HTTP de la API (sin axios) |
| pnpm | Package manager del frontend |

**Puertos**: Backend `localhost:8000` · Frontend `localhost:5173` · Docs API `localhost:8000/docs`

---

## Base de Conocimiento

| # | Archivo | Qué tiene |
|---|---------|-----------|
| 01 | [knowledge-base/01_vision_y_objetivos.md](knowledge-base/01_vision_y_objetivos.md) | Propósito, actores, alcance |
| 02 | [knowledge-base/02_descripcion_general.md](knowledge-base/02_descripcion_general.md) | Stack, arquitectura, puertos |
| 03 | [knowledge-base/03_actores_y_roles.md](knowledge-base/03_actores_y_roles.md) | Rutas públicas, endpoints |
| 04 | [knowledge-base/04_modelo_de_datos.md](knowledge-base/04_modelo_de_datos.md) | Entidades, ERD, schemas Pydantic |
| 05 | [knowledge-base/05_reglas_de_negocio.md](knowledge-base/05_reglas_de_negocio.md) | 19 reglas frontend/backend/entrega |
| 06 | [knowledge-base/06_funcionalidades.md](knowledge-base/06_funcionalidades.md) | 33 historias en 6 épicas con puntos |
| 07 | [knowledge-base/07_flujos_principales.md](knowledge-base/07_flujos_principales.md) | Flujos E2E + patrón fetch nativo |
| 08 | [knowledge-base/08_arquitectura_propuesta.md](knowledge-base/08_arquitectura_propuesta.md) | Estructura de dirs, naming, CORS |
| 09 | [knowledge-base/09_decisiones_y_supuestos.md](knowledge-base/09_decisiones_y_supuestos.md) | 10 decisiones + supuestos confirmados |
| 10 | [knowledge-base/10_preguntas_abiertas.md](knowledge-base/10_preguntas_abiertas.md) | Inconsistencias + preguntas pendientes |

**Leer antes de codear**: `04_modelo_de_datos.md` + `08_arquitectura_propuesta.md` + `05_reglas_de_negocio.md`

⚠️ **PA-01 pendiente**: el SVG del modelo de datos del módulo "Ventas, Pagos & Trazabilidad" no está disponible en el PDF. Asumimos Pedido + DetallePedido como únicas entidades del módulo. Confirmar con el docente si hay entidades adicionales (Pago, EstadoPedido).

---

## Skills Disponibles

Los compact rules de cada skill los resuelve el orquestador desde `.atl/skill-registry.md` (generado por `skill-registry`; no versionado — no está en el repo).

| Agente | Rol | Skills que carga |
|--------|-----|-----------------|
| Backend Core | FastAPI + SQLAlchemy + Pydantic + Repository/UoW | `fastapi` · `pydantic` |
| Backend Testing | pytest + httpx para tests de API | `python-testing` |
| Frontend | React + TypeScript + TanStack + Tailwind | `vercel-react-best-practices` · `tailwind` |
| Orquestador | OPSX — proponer/aplicar/archivar changes | `roadmap-generator` · `kb-creator` |

---

## Roadmap de Changes

Archivo completo: [CHANGES.md](CHANGES.md)

**12 changes · 3 fases · Camino crítico**: `C-01 → C-02 → C-03 → C-05 → C-07 → C-08 → C-06`

| ID | Change | Fase | Depends on |
|----|--------|------|-----------|
| C-01 | `foundation-setup` | Fundación | — |
| C-02 | `backend-core-infrastructure` | Fundación | C-01 |
| C-03 | `backend-categorias` | Backend CRUD | C-02 |
| C-04 | `backend-ingredientes` | Backend CRUD | C-02 |
| C-05 | `backend-productos` | Backend CRUD | C-03 |
| C-06 | `rest-client-demos` | Backend CRUD | C-07 |
| C-07 | `backend-pedidos` | Backend CRUD | C-03 |
| C-08 | `backend-detalle-pedido` | Backend CRUD | C-05, C-07 |
| C-09 | `frontend-setup` | Frontend SPA | C-02 |
| C-10 | `frontend-categorias` | Frontend SPA | C-09, C-03 |
| C-11 | `frontend-productos` | Frontend SPA | C-09, C-05 |
| C-12 | `frontend-ingredientes` | Frontend SPA | C-09, C-04 |

**Primer change**: `/opsx:propose C-01-foundation-setup`

---

## Reglas Duras (específicas del proyecto)

### Backend Python

- **NUNCA** `camelCase` en Python → usar `snake_case` en variables, funciones, nombres de archivo y tablas DB.
- **NUNCA** omitir type hints → todos los parámetros y retornos de función deben estar anotados.
- **NUNCA** omitir `extra='forbid'` en schemas de entrada → todos los schemas `Create`/`Update` usan `model_config = ConfigDict(extra='forbid')`.
- **NUNCA** instalar dependencias globalmente → el entorno virtual siempre en `.venv/` en la raíz del backend.

### Frontend TypeScript / React

- **NUNCA** usar `any` en TypeScript → tipado explícito siempre; si es inevitable, usar `unknown` con type guards.
- **NUNCA** definir interfaces de dominio dispersas → todas las interfaces TypeScript en `src/types/index.ts` en PascalCase.
- **NUNCA** usar `axios` ni otras librerías HTTP → solo `fetch` nativo con `async/await` (requerimiento explícito del TP).
- **NUNCA** agregar lógica de negocio en `App.tsx` → solo `<BrowserRouter>` + `<Routes>` + `<Navbar>`. Cero `useState`/`useEffect` en App.

---

## Flujo de Trabajo

```
1. Leer KB relevante para el change (ver "Leer antes" en CHANGES.md)
2. /opsx:propose C-NN-nombre  →  genera proposal + design + tasks
3. /opsx:apply C-NN-nombre    →  implementa tareas (TDD: RED→GREEN→REFACTOR)
4. /opsx:archive C-NN-nombre  →  sincroniza specs + cierra el change
5. Marcar [x] el change en CHANGES.md
```

**Paralelismo disponible desde GATE 2** (cuando C-02 esté completo): C-03, C-04 y C-09 pueden ejecutarse en paralelo con agentes separados.
