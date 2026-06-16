## ADDED Requirements

### Requirement: Modelo Categoria persistido en SQLite
El sistema SHALL definir `class Categoria(Base)` en `app/modules/categorias/models.py` con tabla `categorias`, columnas `id` (PK autoincrement), `nombre` (String, not null, unique) y `descripcion` (String, nullable). La tabla SHALL crearse en SQLite al iniciar la app con `Base.metadata.create_all(engine)`.

#### Scenario: Tabla categorias creada al arrancar
- **WHEN** se ejecuta `Base.metadata.create_all(engine)` con el modelo importado
- **THEN** existe la tabla `categorias` con columnas `id`, `nombre`, `descripcion` en la base de datos

#### Scenario: Unicidad de nombre a nivel de DB
- **WHEN** se intenta insertar dos categorías con el mismo `nombre`
- **THEN** la segunda inserción lanza un error de integridad de base de datos (IntegrityError)

### Requirement: Schemas Pydantic para Categoria
El sistema SHALL definir en `app/modules/categorias/schemas.py` tres schemas:
- `CategoriaCreate`: `nombre` (str, required), `descripcion` (str | None = None), `extra='forbid'`
- `CategoriaUpdate`: `nombre` (str | None = None), `descripcion` (str | None = None), `extra='forbid'`
- `CategoriaResponse`: `id` (int), `nombre` (str), `descripcion` (str | None), `from_attributes=True`

#### Scenario: CategoriaCreate rechaza campos extra
- **WHEN** se instancia `CategoriaCreate(nombre="Bebidas", campo_extra="x")`
- **THEN** Pydantic lanza `ValidationError` con mensaje de campo extra no permitido

#### Scenario: CategoriaCreate requiere nombre
- **WHEN** se instancia `CategoriaCreate()` sin pasar `nombre`
- **THEN** Pydantic lanza `ValidationError` indicando que `nombre` es requerido

#### Scenario: CategoriaResponse serializa desde ORM
- **WHEN** se crea `CategoriaResponse.model_validate(categoria_orm_instance)`
- **THEN** retorna un objeto con `id`, `nombre`, `descripcion` correctamente mapeados

### Requirement: CategoriaRepository y CategoriaUoW
El sistema SHALL definir `CategoriaRepository(BaseRepository[Categoria])` en `repository.py` y `CategoriaUoW(BaseUoW)` en `unit_of_work.py`. `CategoriaUoW.__init__` SHALL instanciar `self.categorias = CategoriaRepository(model=Categoria, session=self.session)`.

#### Scenario: CategoriaUoW expone repositorio de categorias
- **WHEN** se usa `with CategoriaUoW() as uow:`
- **THEN** `uow.categorias` es una instancia válida de `CategoriaRepository` con acceso a todos los métodos CRUD heredados

#### Scenario: CategoriaRepository hereda CRUD sin reimplementación
- **WHEN** se llama `uow.categorias.get_all()` dentro de un bloque `with CategoriaUoW()`
- **THEN** retorna la lista de todas las categorías sin que `CategoriaRepository` redefina el método

### Requirement: CategoriaService con operaciones CRUD
El sistema SHALL definir `CategoriaService` en `app/modules/categorias/service.py` con los métodos:
- `listar() -> list[Categoria]`
- `obtener(id: int) -> Categoria` — lanza `HTTPException(404)` si no existe
- `crear(data: CategoriaCreate) -> Categoria` — lanza `HTTPException(409)` si `nombre` ya existe
- `actualizar(id: int, data: CategoriaUpdate) -> Categoria` — actualización parcial; lanza `HTTPException(404)` si no existe
- `eliminar(id: int) -> bool` — lanza `HTTPException(404)` si no existe

#### Scenario: listar retorna lista vacía inicialmente
- **WHEN** no hay categorías y se llama `CategoriaService().listar()`
- **THEN** retorna `[]`

#### Scenario: obtener lanza 404 si no existe
- **WHEN** se llama `CategoriaService().obtener(9999)`
- **THEN** se lanza `HTTPException` con `status_code=404`

#### Scenario: crear registra una nueva categoría
- **WHEN** se llama `CategoriaService().crear(CategoriaCreate(nombre="Bebidas"))`
- **THEN** retorna una `Categoria` con `id` asignado y `nombre="Bebidas"`

#### Scenario: crear lanza 409 con nombre duplicado
- **WHEN** ya existe una categoría con `nombre="Bebidas"` y se intenta crear otra con el mismo nombre
- **THEN** se lanza `HTTPException` con `status_code=409`

#### Scenario: actualizar modifica solo los campos no-None
- **WHEN** existe una categoría con `nombre="Bebidas", descripcion="desc"` y se llama `actualizar(id, CategoriaUpdate(nombre="Aguas"))`
- **THEN** la categoría actualizada tiene `nombre="Aguas"` y `descripcion="desc"` (sin cambio)

#### Scenario: eliminar devuelve True y la categoría desaparece
- **WHEN** existe una categoría con `id=1` y se llama `eliminar(1)`
- **THEN** `obtener(1)` lanza `HTTPException(404)` en la siguiente llamada

### Requirement: API REST de Categorias
El sistema SHALL exponer 5 endpoints en `app/modules/categorias/router.py` registrado en `main.py`:

| Método | Ruta | Response |
|--------|------|----------|
| GET | `/categorias` | `list[CategoriaResponse]` 200 |
| GET | `/categorias/{id}` | `CategoriaResponse` 200 \| 404 |
| POST | `/categorias` | `CategoriaResponse` 201 \| 409 |
| PUT | `/categorias/{id}` | `CategoriaResponse` 200 \| 404 |
| DELETE | `/categorias/{id}` | `{"ok": true}` 200 \| 404 |

#### Scenario: GET /categorias retorna lista vacía
- **WHEN** no hay categorías y se hace `GET /categorias`
- **THEN** la respuesta es HTTP 200 con body `[]`

#### Scenario: POST /categorias crea categoría y retorna 201
- **WHEN** se hace `POST /categorias` con body `{"nombre": "Bebidas"}`
- **THEN** la respuesta es HTTP 201 con body que incluye `id` y `nombre: "Bebidas"`

#### Scenario: GET /categorias/{id} retorna 404 si no existe
- **WHEN** se hace `GET /categorias/9999`
- **THEN** la respuesta es HTTP 404

#### Scenario: PUT /categorias/{id} actualiza parcialmente
- **WHEN** existe la categoría `id=1` y se hace `PUT /categorias/1` con body `{"nombre": "Aguas"}`
- **THEN** la respuesta es HTTP 200 con `nombre: "Aguas"` y los demás campos intactos

#### Scenario: DELETE /categorias/{id} elimina y retorna ok
- **WHEN** existe la categoría `id=1` y se hace `DELETE /categorias/1`
- **THEN** la respuesta es HTTP 200 con body `{"ok": true}` y una llamada posterior a `GET /categorias/1` retorna 404

#### Scenario: POST /categorias con nombre duplicado retorna 409
- **WHEN** ya existe una categoría con `nombre="Bebidas"` y se hace `POST /categorias` con el mismo nombre
- **THEN** la respuesta es HTTP 409
