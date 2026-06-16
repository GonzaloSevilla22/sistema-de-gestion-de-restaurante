from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.modules.categorias.router import router as categorias_router
from app.modules.detalle_pedido.router import router as detalle_pedido_router
from app.modules.health.router import router as health_router
from app.modules.ingredientes.router import router as ingredientes_router
from app.modules.pedidos.router import router as pedidos_router
from app.modules.productos.router import router as productos_router

app = FastAPI(title="TP5 — Sistema de Catálogo", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router)
app.include_router(categorias_router)
app.include_router(ingredientes_router)
app.include_router(productos_router)
app.include_router(pedidos_router)
app.include_router(detalle_pedido_router)
