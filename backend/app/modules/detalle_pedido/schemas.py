from pydantic import BaseModel, ConfigDict


class DetallePedidoCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    pedido_id: int
    producto_id: int
    cantidad: int
    precio_unitario: float


class DetallePedidoUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    cantidad: int | None = None
    precio_unitario: float | None = None


class DetallePedidoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    pedido_id: int
    producto_id: int
    cantidad: int
    precio_unitario: float
    subtotal: float
