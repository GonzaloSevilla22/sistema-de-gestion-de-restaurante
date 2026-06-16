# Design: C-05 — backend-productos

## Modelo de datos

```python
class Producto(Base):
    __tablename__ = "productos"
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String, nullable=False)
    descripcion = Column(String, nullable=True)
    precio = Column(Float, nullable=False)
    categoria_id = Column(Integer, ForeignKey("categorias.id"), nullable=False)
```

- Sin `relationship()` ORM — la validación FK se hace explícitamente en el service.
- `descripcion` nullable.
- `precio` Float obligatorio.

## Schemas Pydantic

| Schema | Campos requeridos | Opcionales |
|--------|------------------|------------|
| `ProductoCreate` | `nombre`, `precio`, `categoria_id` | `descripcion` |
| `ProductoUpdate` | — (todos opcionales) | `nombre`, `descripcion`, `precio`, `categoria_id` |
| `ProductoResponse` | `id`, `nombre`, `precio`, `categoria_id` | `descripcion` |

Todos los schemas `Create`/`Update` usan `ConfigDict(extra="forbid")`.

## Arquitectura de capas

### ProductoUoW — patrón FK-aware

```python
class ProductoUoW(BaseUoW):
    def __init__(self):
        super().__init__()
        self.productos = ProductoRepository(model=Producto, session=self.session)
        self.categorias = CategoriaRepository(model=Categoria, session=self.session)
```

El UoW expone `self.categorias` en la misma sesión para que el service pueda validar que la categoría existe antes de hacer el INSERT/UPDATE. Esto evita depender de errores de FK a nivel de DB.

### ProductoService — validación explícita

```python
def crear(self, data):
    with self.uow_factory() as uow:
        if uow.categorias.get_by_id(data.categoria_id) is None:
            raise HTTPException(404, ...)
        ...
```

## Endpoints

| Método | Path | Status | Descripción |
|--------|------|--------|-------------|
| GET | `/productos` | 200 | Lista todos |
| GET | `/productos/{id}` | 200 / 404 | Obtener por id |
| POST | `/productos` | 201 / 404 | Crear (404 si categoria_id inválido) |
| PUT | `/productos/{id}` | 200 / 404 | Actualizar (404 si producto o categoría no existe) |
| DELETE | `/productos/{id}` | 200 / 404 | Eliminar |

## Estrategia de tests (TDD)

Capas: model+schema (9 tests), service (10 tests incluyendo validación FK), endpoints (8 tests).
Los tests de service crean una categoría real via `CategoriaService` antes de cada operación que lo requiere.
