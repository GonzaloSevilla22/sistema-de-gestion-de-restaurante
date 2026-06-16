# 05 — Reglas de Negocio

## Frontend

| Código | Regla |
|--------|-------|
| RN-01 | El frontend consume la API exclusivamente mediante **fetch nativo** (no axios u otras librerías HTTP). |
| RN-02 | Cada página (`CategoriesPage`, `ProductsPage`, `IngredientsPage`) maneja su propia lógica (useQuery, useMutation, modal, form, table). No se comparte lógica de estado entre páginas. |
| RN-03 | `App.tsx` **no tiene lógica de negocio**: solo define rutas, renderiza el Navbar y muestra las páginas. |
| RN-04 | Cada página tiene un botón "Nueva [entidad]" que abre un modal para el formulario de creación. |
| RN-05 | El mismo modal se reutiliza para crear y editar. El estado del modal se controla con `useState` (booleano). El modal se cierra al guardar exitosamente o al cancelar. |
| RN-06 | Los formularios usan **TanStack Form** con validación de tipos. |
| RN-07 | Las listas usan **TanStack Table** con columnas tipadas. |
| RN-08 | Todas las interfaces TypeScript están tipadas (props, respuestas de API, formularios). No deben existir errores de TS en consola. |
| RN-09 | La aplicación inicia en `/categories`. |
| RN-10 | Los estilos se aplican con **Tailwind CSS** directamente en el JSX. |

## Backend

| Código | Regla |
|--------|-------|
| RN-11 | El backend implementa la arquitectura **Models → Schemas → Repository → UoW → Service → Router** para cada módulo. |
| RN-12 | **CORS** está configurado para permitir peticiones desde `http://localhost:5173`. |
| RN-13 | Los endpoints de **Pedido y DetallePedido** solo se construyen en el backend y se demuestran vía archivo `.http` (REST Client). No requieren UI. |
| RN-14 | Los datos de los schemas Pydantic son validados estrictamente (tipos, campos requeridos). |
| RN-15 | El backend se ejecuta con `python -m fastapi dev main.py`. |
| RN-16 | La documentación de la API queda disponible automáticamente en `http://localhost:8000/docs`. |

## Entrega

| Código | Regla |
|--------|-------|
| RN-17 | La carpeta `node_modules` debe eliminarse antes de comprimir el frontend. |
| RN-18 | La carpeta `.venv` debe eliminarse antes de comprimir el backend. |
| RN-19 | Se entrega un `.zip` para el frontend y otro `.zip` para el backend. |
