# data-access-layer

## Purpose

Defines the generic data-access abstractions (SQLAlchemy engine/session setup, BaseRepository, BaseUoW) that all business modules extend to achieve consistent, testable CRUD operations and transactional control.

## Requirements

### Requirement: SQLAlchemy engine y sesión configurados
El módulo `app/core/database.py` SHALL exponer `engine`, `SessionLocal`, `Base` (declarative base) y la función `get_db()` como FastAPI dependency.

#### Scenario: Base permite declarar modelos SQLAlchemy
- **WHEN** un módulo define `class Categoria(Base): __tablename__ = "categorias"`
- **THEN** `Base.metadata.create_all(engine)` crea la tabla `categorias` en SQLite

#### Scenario: get_db provee y cierra sesión automáticamente
- **WHEN** un endpoint FastAPI usa `db: Session = Depends(get_db)`
- **THEN** la sesión se abre antes de ejecutar el handler y se cierra en el finally, incluso si ocurre una excepción

### Requirement: BaseRepository[T] genérico con operaciones CRUD
La clase `BaseRepository[T]` SHALL implementar `get_all()`, `get_by_id(id)`, `add(entity)`, `update(entity)`, `delete(id)` usando la sesión SQLAlchemy inyectada en el constructor.

#### Scenario: get_all retorna lista de entidades
- **WHEN** la tabla tiene N registros y se llama `repo.get_all()`
- **THEN** retorna una lista de N instancias del modelo `T`

#### Scenario: get_by_id retorna None si no existe
- **WHEN** se llama `repo.get_by_id(9999)` y el id no existe en la tabla
- **THEN** retorna `None`

#### Scenario: add persiste la entidad y retorna instancia con id asignado
- **WHEN** se llama `repo.add(entity)` dentro de una sesión activa
- **THEN** `entity.id` tiene un valor entero asignado por la DB después del flush

#### Scenario: delete retorna False si el id no existe
- **WHEN** se llama `repo.delete(9999)` y el id no existe
- **THEN** retorna `False` sin lanzar excepción

#### Scenario: delete retorna True y remueve la entidad si existe
- **WHEN** se llama `repo.delete(id)` y el id existe
- **THEN** retorna `True` y la entidad ya no aparece en `get_all()`

### Requirement: BaseUoW con context manager transaccional
La clase `BaseUoW` SHALL implementar `__enter__`/`__exit__` tal que un bloque `with UoW() as uow:` realice commit si no hay excepción y rollback si la hay, cerrando la sesión en ambos casos.

#### Scenario: Commit automático al salir sin excepción
- **WHEN** se ejecuta `with BaseUoW() as uow:` y el bloque termina sin excepción
- **THEN** los cambios en `uow.session` quedan persistidos en la DB

#### Scenario: Rollback automático al salir con excepción
- **WHEN** se ejecuta `with BaseUoW() as uow:` y el bloque lanza una excepción
- **THEN** los cambios en `uow.session` son revertidos y la excepción se propaga

#### Scenario: Sesión cerrada después del bloque with
- **WHEN** el bloque `with BaseUoW()` termina (con o sin excepción)
- **THEN** `uow.session` está cerrado y no puede usarse fuera del bloque

### Requirement: Módulos de negocio extienden BaseRepository y BaseUoW
Cada módulo de negocio (categorias, productos, ingredientes, pedidos, detalle_pedido) SHALL definir su repositorio concreto como `class XxxRepository(BaseRepository[Xxx])` y su UoW como `class XxxUoW(BaseUoW)` exponiendo `self.xxx: XxxRepository`.

#### Scenario: CategoriaRepository hereda operaciones CRUD
- **WHEN** se instancia `CategoriaRepository(model=Categoria, session=db)`
- **THEN** `get_all()`, `get_by_id()`, `add()`, `update()`, `delete()` funcionan sin redefinición

#### Scenario: CategoriaUoW expone repositorio tipado
- **WHEN** se usa `with CategoriaUoW() as uow:`
- **THEN** `uow.categorias` es una instancia de `CategoriaRepository` disponible dentro del bloque
