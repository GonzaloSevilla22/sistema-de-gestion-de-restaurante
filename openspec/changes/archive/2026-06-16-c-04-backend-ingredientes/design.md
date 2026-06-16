# Design: C-04 — backend-ingredientes

## Modelo de datos

```python
class Ingrediente(Base):
    __tablename__ = "ingredientes"
    id = Column(Integer, primary_key=True, autoincrement=True)
    nombre = Column(String, nullable=False)
    unidad = Column(String, nullable=False)
    stock = Column(Float, nullable=True)
```

- Sin `unique=True` en `nombre` (a diferencia de Categoria): el TP no exige unicidad de ingredientes.
- `stock` nullable: un ingrediente puede existir sin stock registrado.

## Schemas Pydantic

| Schema | Campos requeridos | Opcionales |
|--------|------------------|------------|
| `IngredienteCreate` | `nombre`, `unidad` | `stock` |
| `IngredienteUpdate` | — (todos opcionales) | `nombre`, `unidad`, `stock` |
| `IngredienteResponse` | `id`, `nombre`, `unidad` | `stock` |

Todos los schemas `Create`/`Update` usan `ConfigDict(extra="forbid")`.

## Arquitectura de capas

Igual que `categorias`:

```
IngredienteRepository → hereda BaseRepository[Ingrediente] (sin override)
IngredienteUoW        → hereda BaseUoW, expone self.ingredientes
IngredienteService    → CRUD: listar, obtener, crear, actualizar, eliminar
router                → prefix="/ingredientes", 5 endpoints
```

## Endpoints

| Método | Path | Status | Descripción |
|--------|------|--------|-------------|
| GET | `/ingredientes` | 200 | Lista todos |
| GET | `/ingredientes/{id}` | 200 / 404 | Obtener por id |
| POST | `/ingredientes` | 201 | Crear |
| PUT | `/ingredientes/{id}` | 200 / 404 | Actualizar (parcial) |
| DELETE | `/ingredientes/{id}` | 200 / 404 | Eliminar |

## Estrategia de tests (TDD)

Capas: model+schema, UoW, service, endpoints — misma estructura que C-03.
No hay caso de conflicto (409) porque nombre no es unique.
