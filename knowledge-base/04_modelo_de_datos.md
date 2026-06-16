# 04 — Modelo de Datos

> **Nota**: El PDF del TP hace referencia a un SVG con el modelo de datos del módulo "Ventas, Pagos & Trazabilidad" que no está disponible. El modelo a continuación se infiere del dominio (sistema de restaurante/catálogo) y los módulos mencionados. Ver `10_preguntas_abiertas.md` para las incertidumbres.

## Entidades principales

### Categoria
```python
class Categoria(Base):
    __tablename__ = "categorias"
    id: int (PK, autoincrement)
    nombre: str (not null, unique)
    descripcion: str | None
```

### Producto
```python
class Producto(Base):
    __tablename__ = "productos"
    id: int (PK, autoincrement)
    nombre: str (not null)
    descripcion: str | None
    precio: float (not null)
    categoria_id: int (FK → categorias.id)
```

### Ingrediente
```python
class Ingrediente(Base):
    __tablename__ = "ingredientes"
    id: int (PK, autoincrement)
    nombre: str (not null)
    unidad: str (ej: "kg", "gr", "unidades")
    stock: float | None
```

### Pedido
```python
class Pedido(Base):
    __tablename__ = "pedidos"
    id: int (PK, autoincrement)
    fecha: datetime (default: now)
    estado: str (ej: "pendiente", "confirmado", "entregado", "cancelado")
    total: float
```

### DetallePedido
```python
class DetallePedido(Base):
    __tablename__ = "detalle_pedido"
    id: int (PK, autoincrement)
    pedido_id: int (FK → pedidos.id)
    producto_id: int (FK → productos.id)
    cantidad: int (not null)
    precio_unitario: float (not null)
    subtotal: float (calculado: cantidad * precio_unitario)
```

## ERD (Entity Relationship Diagram)

```
CATEGORIA (1) ──────── (N) PRODUCTO
                              │
                              │ (N)
                              │
PEDIDO (1) ─────── (N) DETALLE_PEDIDO

INGREDIENTE ── (standalone — relación con Producto no especificada en el TP)
```

## Relaciones

| Relación | Tipo | Descripción |
|----------|------|-------------|
| Categoria → Producto | 1:N | Un producto pertenece a una categoría |
| Pedido → DetallePedido | 1:N | Un pedido tiene múltiples líneas de detalle |
| Producto → DetallePedido | 1:N | Un producto puede aparecer en muchos detalles |

## Schemas Pydantic (por entidad)

Cada módulo define al menos:
- `XxxCreate` — campos requeridos para POST
- `XxxUpdate` — campos opcionales para PUT
- `XxxResponse` — lo que devuelve la API (incluye `id`)

## Seed data sugerido

```python
# categorias
[{"nombre": "Bebidas", "descripcion": "Bebidas frías y calientes"},
 {"nombre": "Platos principales", "descripcion": "Comidas de fondo"},
 {"nombre": "Postres", "descripcion": "Dulces y helados"}]

# ingredientes
[{"nombre": "Harina", "unidad": "kg", "stock": 50.0},
 {"nombre": "Tomate", "unidad": "kg", "stock": 20.0},
 {"nombre": "Queso", "unidad": "kg", "stock": 10.0}]
```
