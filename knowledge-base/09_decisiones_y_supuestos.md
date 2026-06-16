# 09 — Decisiones y Supuestos

## Decisiones de diseño

| ID | Decisión | Alternativa descartada | Razón |
|----|----------|----------------------|-------|
| D-01 | Usar **fetch nativo** en lugar de axios | axios, ky, swr-fetcher | Requerimiento explícito del TP |
| D-02 | **TanStack Form** para formularios | react-hook-form, formik | Requerimiento explícito del TP |
| D-03 | **TanStack Table** para listados | react-table v7, AG Grid | Requerimiento explícito del TP |
| D-04 | **React Router DOM** para navegación | Next.js, Remix | TP indica SPA con Vite, no SSR |
| D-05 | **App.tsx sin lógica de negocio** — solo routing + Navbar | Lógica centralizada en App | Requerimiento explícito del TP (orden profesional) |
| D-06 | Cada página es autónoma con su propio estado | Contexto global, Redux | TP indica que "cada página maneja su propia lógica" |
| D-07 | **SQLite** para la base de datos (asumido) | PostgreSQL | Simplicidad para entorno académico local; no requiere servidor externo |
| D-08 | Arquitectura **Models-Schemas-Repository-UoW-Service-Router** | MVC tradicional, CRUD directo | Requerimiento explícito del TP — aplicar aprendido en unidades anteriores |
| D-09 | Pydantic para validación de todos los schemas | Marshmallow, dataclasses | FastAPI usa Pydantic nativamente |
| D-10 | Un solo modal reutilizable por entidad (crear + editar) | Modales separados | Simplifica el código y es el patrón indicado en el TP |

## Supuestos inferidos del TP

| ID | Supuesto | Justificación |
|----|----------|--------------|
| S-01 | **CONFIRMADO:** La base de datos es **SQLite** | Confirmado por el estudiante. Archivo local, sin servidor adicional. |
| S-02 | **Suposición:** Los Ingredientes no tienen relación directa con Productos en este TP | El SVG de modelo no está disponible. El TP lista Ingredientes como un CRUD separado sin especificar FK. |
| S-03 | **Suposición:** Pedido tiene campos `fecha`, `estado`, `total` | Inferido del dominio. El TP no muestra el SVG del modelo de datos. |
| S-04 | **Suposición:** No hay autenticación | El TP no la menciona y no está en el rubrica ni en las conclusiones esperadas. |
| S-05 | **CONFIRMADO:** Arrancamos el proyecto **desde cero** (no hay código base de Unidad 3) | Confirmado por el estudiante. Backend y frontend se crean de cero. |
| S-06 | **CONFIRMADO:** pnpm es el package manager del frontend | El TP indica `pnpm add react-router-dom`. Confirmado. |
| S-07 | **CONFIRMADO:** Los hooks `useQuery` y `useMutation` son de **@tanstack/react-query** (TanStack Query v5) | Confirmado por el estudiante. |

## Notas sobre el TP base (Unidad 3)

El TP de Unidad 5 **extiende** el de Unidad 3. Es probable que el proyecto base ya tenga:
- Estructura de backend (FastAPI + SQLAlchemy)
- Algunos módulos del sistema (productos, categorías posiblemente)
- Setup del entorno virtual

El trabajo de Unidad 5 agrega el frontend React y amplía el backend con Ventas/Pagos/Trazabilidad.
