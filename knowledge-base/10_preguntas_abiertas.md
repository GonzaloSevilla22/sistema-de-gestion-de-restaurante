# 10 — Preguntas Abiertas e Inconsistencias

## Preguntas críticas (bloquean implementación)

| ID | Pregunta | Impacto |
|----|----------|---------|
| PA-01 | **¿Cuál es el modelo de datos del módulo "Ventas, Pagos & Trazabilidad"?** El PDF hace referencia a un SVG adjunto que no está disponible. ¿Los modelos son exactamente Pedido/DetallePedido o hay entidades adicionales (Pago, EstadoPedido, etc.)? | Alto — define los modelos del backend |
| PA-02 | **¿Existe ya un proyecto base de Unidad 3?** El TP dice "tomando como base el TP de la unidad 3". ¿Hay código ya escrito que debemos reutilizar o extender? | Alto — puede cambiar el punto de partida |
| PA-03 | **¿TanStack Query (`@tanstack/react-query`) está ya instalado?** El TP menciona `useQuery` y `useMutation` sin especificar si son de TanStack Query o son custom hooks. Si son custom hooks con fetch nativo, la implementación es diferente. | Alto — define la gestión de estado del servidor |

## Preguntas medias (no bloquean, pero afectan calidad)

| ID | Pregunta | Impacto |
|----|----------|---------|
| PA-04 | **¿La base de datos a usar es SQLite o PostgreSQL?** El TP no lo especifica. | Medio — cambia el `DATABASE_URL` y las dependencias |
| PA-05 | **¿Los Ingredientes tienen relación con Productos?** En muchos sistemas de restaurante, los productos tienen ingredientes (relación N:M). El TP lo lista como CRUD separado sin especificar FK. | Medio — afecta el modelo de datos |
| PA-06 | **¿El modelo Pedido incluye información del cliente?** (nombre, dirección, etc.) o es solo un identificador interno. | Medio — afecta los schemas |
| PA-07 | **¿El módulo "Pagos" implica una entidad `Pago` separada?** El TP menciona "Ventas, Pagos & Trazabilidad" como el módulo a modelar. | Medio — puede requerir entidades adicionales |

## Inconsistencias detectadas en el PDF

| ID | Inconsistencia |
|----|---------------|
| IC-01 | En la sección "Navbar", el TP lista 3 links pero repite "Link a **Productos**" dos veces (el tercero debería ser "Link a **Ingredientes**"). Se asume que el tercer link es `/ingredients`. |
| IC-02 | La sección "Conclusiones esperadas" menciona "`useState` y `useEffect` utilizados en `App.tsx`" pero la sección h) indica explícitamente que **App.tsx ya no tiene lógica de negocio** (solo routing + Navbar). La conclusión parece referirse a la versión anterior del TP. Se prioriza la sección h) como el comportamiento esperado actual. |
| IC-03 | El módulo de datos del SVG adjunto no está disponible en el PDF procesado. |

## Próximos pasos sugeridos

1. Confirmar si existe código base del TP Unidad 3 para compartir
2. Confirmar si TanStack Query está en el stack o si useQuery/useMutation son custom hooks
3. Pedir el SVG del modelo de datos si está disponible
4. Iniciar con el backend primero (modelos, DB), luego el frontend
