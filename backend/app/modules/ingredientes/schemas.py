from pydantic import BaseModel, ConfigDict


class IngredienteCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    nombre: str
    unidad: str
    stock: float | None = None


class IngredienteUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    nombre: str | None = None
    unidad: str | None = None
    stock: float | None = None


class IngredienteResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str
    unidad: str
    stock: float | None = None
