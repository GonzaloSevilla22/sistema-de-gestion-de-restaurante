# backend-foundation

## Purpose

Establishes the foundational structure and configuration for the backend service, including project layout, Python environment, core abstractions (BaseRepository, BaseUoW), and essential endpoints.

## Requirements

### Requirement: Estructura de carpetas del backend
El sistema SHALL tener la siguiente estructura de carpetas en `backend/`:
```
backend/
├── app/
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── repository.py
│   │   └── unit_of_work.py
│   └── modules/
│       └── health/
│           └── router.py
├── .env
├── main.py
└── requirements.txt
```

#### Scenario: La carpeta backend existe con la estructura correcta
- **WHEN** se ejecuta `ls backend/app/core/`
- **THEN** se listan `config.py`, `database.py`, `repository.py`, `unit_of_work.py`

### Requirement: Entorno virtual Python
El sistema SHALL tener un entorno virtual Python en `backend/.venv/` creado con `python -m venv .venv`.

#### Scenario: El entorno virtual existe
- **WHEN** se accede a `backend/.venv/`
- **THEN** la carpeta existe y contiene los binarios de Python

### Requirement: Dependencias del backend instaladas
El sistema SHALL tener un `backend/requirements.txt` con las dependencias mínimas: `fastapi[standard]`, `sqlalchemy`, `pydantic-settings`, `python-dotenv`.

#### Scenario: requirements.txt existe y tiene dependencias clave
- **WHEN** se lee `backend/requirements.txt`
- **THEN** contiene al menos `fastapi`, `sqlalchemy`, `pydantic-settings`

### Requirement: main.py con CORS configurado
El sistema SHALL tener `backend/main.py` con una app FastAPI que incluye el middleware CORS configurado para `http://localhost:5173`.

#### Scenario: El servidor arranca sin errores
- **WHEN** se ejecuta `python -m fastapi dev main.py` desde `backend/`
- **THEN** el servidor escucha en `http://localhost:8000` sin errores

#### Scenario: CORS permite peticiones del frontend
- **WHEN** el frontend en `localhost:5173` hace un request a `localhost:8000`
- **THEN** el servidor responde sin error de CORS

### Requirement: FastAPI app configurada con CORS
La aplicación FastAPI SHALL configurar `CORSMiddleware` con `allow_origins=["http://localhost:5173"]`, `allow_methods=["*"]` y `allow_headers=["*"]` antes de registrar cualquier router de negocio.

#### Scenario: CORS permite peticiones desde el frontend local
- **WHEN** el navegador en `http://localhost:5173` realiza una petición `OPTIONS` o `GET` a `http://localhost:8000`
- **THEN** la respuesta incluye el header `Access-Control-Allow-Origin: http://localhost:5173`

#### Scenario: CORS rechaza orígenes no permitidos
- **WHEN** una petición llega desde un origen distinto a `http://localhost:5173`
- **THEN** la respuesta NO incluye `Access-Control-Allow-Origin` para ese origen

### Requirement: Configuración centralizada vía pydantic-settings
La app SHALL exponer una instancia global `settings` de la clase `Settings(BaseSettings)` que lea `DATABASE_URL` desde el archivo `.env` con fallback a `sqlite:///./app.db`.

#### Scenario: Settings lee DATABASE_URL desde .env
- **WHEN** existe `backend/.env` con `DATABASE_URL=sqlite:///./app.db`
- **THEN** `settings.DATABASE_URL` retorna `"sqlite:///./app.db"`

#### Scenario: Settings usa fallback si no hay .env
- **WHEN** no existe archivo `.env`
- **THEN** `settings.DATABASE_URL` retorna el valor por defecto `"sqlite:///./app.db"`

### Requirement: Health check endpoint
El sistema SHALL exponer `GET /health` que devuelva `{"status": "ok"}`.

#### Scenario: Health check responde correctamente
- **WHEN** se hace `GET http://localhost:8000/health`
- **THEN** la respuesta es `200 OK` con body `{"status": "ok"}`

#### Scenario: Health check accesible en docs
- **WHEN** se accede a `http://localhost:8000/docs`
- **THEN** el endpoint `GET /health` aparece listado y es ejecutable desde la UI Swagger

### Requirement: BaseRepository genérico
El sistema SHALL tener una clase `BaseRepository[T]` en `app/core/repository.py` con métodos: `get_all()`, `get_by_id(id)`, `add(entity)`, `update(entity)`, `delete(id)`.

#### Scenario: BaseRepository puede ser extendido por módulos
- **WHEN** un módulo define `class CategoriaRepository(BaseRepository[Categoria])`
- **THEN** hereda los métodos CRUD sin reimplementarlos

### Requirement: BaseUoW genérico
El sistema SHALL tener una clase `BaseUoW` en `app/core/unit_of_work.py` que actúa como context manager de sesión SQLAlchemy.

#### Scenario: BaseUoW provee sesión en context manager
- **WHEN** se usa `async with UoW() as uow:`
- **THEN** `uow.session` es una sesión SQLAlchemy activa que se commitea o rollbackea al salir

### Requirement: Seed script de datos iniciales
El proyecto SHALL incluir `backend/seed.py` que inserte registros de ejemplo para categorías e ingredientes en la base de datos, sin duplicar si ya existen.

#### Scenario: Ejecución del seed crea registros iniciales
- **WHEN** se ejecuta `python seed.py` con la DB vacía
- **THEN** existen al menos 3 categorías y 3 ingredientes en la base de datos

#### Scenario: Seed es idempotente
- **WHEN** se ejecuta `python seed.py` más de una vez
- **THEN** no se generan errores ni registros duplicados
