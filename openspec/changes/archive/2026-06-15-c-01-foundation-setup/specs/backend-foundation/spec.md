## ADDED Requirements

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

### Requirement: Health check endpoint
El sistema SHALL exponer `GET /health` que devuelva `{"status": "ok"}`.

#### Scenario: Health check responde correctamente
- **WHEN** se hace `GET http://localhost:8000/health`
- **THEN** la respuesta es `200 OK` con body `{"status": "ok"}`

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
