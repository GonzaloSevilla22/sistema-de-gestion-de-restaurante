"""
Seed script — populates the database with initial sample data.
Run from the backend/ directory after the server has been started at least once
(so that app.db exists and all tables are created).

Usage: python seed.py
"""
from app.core.database import SessionLocal, engine, Base


def _seed_categorias(session) -> None:
    from app.modules.categorias.models import Categoria

    entries = [
        {"nombre": "Bebidas", "descripcion": "Bebidas frías y calientes"},
        {"nombre": "Platos principales", "descripcion": "Comidas de fondo"},
        {"nombre": "Postres", "descripcion": "Dulces y helados"},
    ]
    for data in entries:
        exists = session.query(Categoria).filter_by(nombre=data["nombre"]).first()
        if not exists:
            session.add(Categoria(**data))


def _seed_ingredientes(session) -> None:
    from app.modules.ingredientes.models import Ingrediente

    entries = [
        {"nombre": "Harina", "unidad": "kg", "stock": 50.0},
        {"nombre": "Tomate", "unidad": "kg", "stock": 20.0},
        {"nombre": "Queso", "unidad": "kg", "stock": 10.0},
    ]
    for data in entries:
        exists = session.query(Ingrediente).filter_by(nombre=data["nombre"]).first()
        if not exists:
            session.add(Ingrediente(**data))


def _seed_productos(session) -> None:
    from app.modules.categorias.models import Categoria
    from app.modules.productos.models import Producto

    bebidas = session.query(Categoria).filter_by(nombre="Bebidas").first()
    platos = session.query(Categoria).filter_by(nombre="Platos principales").first()
    postres = session.query(Categoria).filter_by(nombre="Postres").first()

    entries = [
        {"nombre": "Agua mineral", "precio": 1.5, "categoria": bebidas},
        {"nombre": "Jugo de naranja", "precio": 3.0, "categoria": bebidas},
        {"nombre": "Pizza margarita", "descripcion": "Tomate y mozzarella", "precio": 12.0, "categoria": platos},
        {"nombre": "Helado de vainilla", "precio": 5.0, "categoria": postres},
    ]
    for data in entries:
        cat = data.pop("categoria")
        if cat is None:
            continue
        exists = session.query(Producto).filter_by(nombre=data["nombre"]).first()
        if not exists:
            session.add(Producto(**data, categoria_id=cat.id))


def _seed_pedidos(session) -> None:
    from app.modules.pedidos.models import Pedido

    entries = [
        {"estado": "pendiente", "total": 0.0},
        {"estado": "confirmado", "total": 250.0},
    ]
    for data in entries:
        session.add(Pedido(**data))


def run() -> None:
    Base.metadata.create_all(engine)
    session = SessionLocal()
    try:
        _seed_categorias(session)
        _seed_ingredientes(session)
        session.flush()
        _seed_productos(session)
        _seed_pedidos(session)
        session.commit()
        print("Seed completed successfully.")
    except Exception as exc:
        session.rollback()
        raise exc
    finally:
        session.close()


if __name__ == "__main__":
    run()
