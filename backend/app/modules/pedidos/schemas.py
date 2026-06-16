from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.modules.detalle_pedido.schemas import DetallePedidoResponse


class PedidoCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    estado: str
    total: float = 0.0


class PedidoUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    estado: str | None = None
    total: float | None = None


class PedidoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    fecha: datetime
    estado: str
    total: float
    detalles: list[DetallePedidoResponse] = []
