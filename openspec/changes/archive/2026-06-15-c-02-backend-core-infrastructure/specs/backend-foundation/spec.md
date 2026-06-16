## ADDED Requirements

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
La API SHALL exponer `GET /health` que retorne HTTP 200 con body `{"status": "ok"}` sin requerir autenticación.

#### Scenario: Health check exitoso
- **WHEN** se realiza `GET http://localhost:8000/health`
- **THEN** la respuesta es HTTP 200 con body `{"status": "ok"}`

#### Scenario: Health check accesible en docs
- **WHEN** se accede a `http://localhost:8000/docs`
- **THEN** el endpoint `GET /health` aparece listado y es ejecutable desde la UI Swagger

### Requirement: Seed script de datos iniciales
El proyecto SHALL incluir `backend/seed.py` que inserte registros de ejemplo para categorías e ingredientes en la base de datos, sin duplicar si ya existen.

#### Scenario: Ejecución del seed crea registros iniciales
- **WHEN** se ejecuta `python seed.py` con la DB vacía
- **THEN** existen al menos 3 categorías y 3 ingredientes en la base de datos

#### Scenario: Seed es idempotente
- **WHEN** se ejecuta `python seed.py` más de una vez
- **THEN** no se generan errores ni registros duplicados
