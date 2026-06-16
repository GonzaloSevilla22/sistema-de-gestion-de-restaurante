# frontend-foundation

## Purpose

Establishes the foundational structure and configuration for the frontend application, including Vite + React + TypeScript setup, styling with Tailwind, data fetching with TanStack Query, and client-side routing.

## Requirements

### Requirement: Proyecto Vite + React + TypeScript inicializado
El sistema SHALL tener un proyecto frontend en `frontend/` creado con Vite y la template `react-ts`, usando pnpm como package manager.

#### Scenario: El proyecto frontend existe y arranca
- **WHEN** se ejecuta `pnpm dev` desde `frontend/`
- **THEN** Vite sirve la app en `http://localhost:5173` sin errores de compilación TypeScript

### Requirement: Tailwind CSS configurado
El sistema SHALL tener Tailwind CSS instalado y configurado en el frontend. Las clases de Tailwind deben aplicarse correctamente en el JSX.

#### Scenario: Tailwind funciona en un componente
- **WHEN** se aplica `className="bg-blue-500 text-white p-4"` en un elemento JSX
- **THEN** el elemento se renderiza con los estilos correspondientes en el navegador

### Requirement: TanStack Query Provider configurado
El sistema SHALL tener `@tanstack/react-query` instalado y un `QueryClient` configurado que wrappea la app desde `main.tsx`.

#### Scenario: QueryClient disponible en toda la app
- **WHEN** cualquier componente dentro de la app usa `useQuery` o `useMutation`
- **THEN** el hook funciona sin error "No QueryClient set"

### Requirement: React Router DOM configurado
El sistema SHALL tener `react-router-dom` instalado y las rutas `/categories`, `/products`, `/ingredients` definidas en `App.tsx`.

#### Scenario: Navegación a /categories funciona
- **WHEN** el usuario navega a `http://localhost:5173/categories`
- **THEN** se renderiza `CategoriesPage` (puede ser un placeholder)

#### Scenario: Navegación a /products funciona
- **WHEN** el usuario navega a `http://localhost:5173/products`
- **THEN** se renderiza `ProductsPage` (puede ser un placeholder)

#### Scenario: Navegación a /ingredients funciona
- **WHEN** el usuario navega a `http://localhost:5173/ingredients`
- **THEN** se renderiza `IngredientsPage` (puede ser un placeholder)

### Requirement: App.tsx solo con routing y Navbar
El sistema SHALL tener un `App.tsx` que SOLO contiene `<BrowserRouter>`, `<Routes>` y `<Navbar>`. Sin `useState`, `useEffect` ni lógica de negocio.

#### Scenario: App.tsx no tiene hooks de lógica
- **WHEN** se inspecciona `src/App.tsx`
- **THEN** no contiene `useState`, `useEffect`, ni llamadas a la API

### Requirement: Navbar con los tres links de navegación
El sistema SHALL tener `src/components/Navbar.tsx` con links a `/categories`, `/products` e `/ingredients` usando React Router `<Link>`.

#### Scenario: Navbar renderiza los tres links
- **WHEN** se renderiza `<Navbar>`
- **THEN** se muestran links a Categorías, Productos e Ingredientes

### Requirement: Interfaces TypeScript centralizadas en src/types/index.ts
El sistema SHALL tener `src/types/index.ts` con las interfaces de dominio del TP.

#### Scenario: Las interfaces existen en el archivo de tipos
- **WHEN** se importa desde `src/types/index.ts`
- **THEN** están disponibles: `Categoria`, `CategoriaCreate`, `Producto`, `ProductoCreate`, `Ingrediente`, `IngredienteCreate`, `Pedido`, `DetallePedido`

### Requirement: Sin errores TypeScript en compilación
El sistema SHALL compilar sin errores de TypeScript (`tsc --noEmit`).

#### Scenario: tsc no reporta errores
- **WHEN** se ejecuta `pnpm tsc --noEmit` desde `frontend/`
- **THEN** el comando termina con exit code 0 sin mensajes de error
