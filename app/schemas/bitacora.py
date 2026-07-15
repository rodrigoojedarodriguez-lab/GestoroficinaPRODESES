from datetime import datetime

from pydantic import BaseModel, ConfigDict


class BitacoraBase(BaseModel):
    nombre_cliente: str
    bitacora: str
    clave_proyecto: str


class BitacoraCreate(BitacoraBase):
    estado: bool = True


class BitacoraRead(BitacoraBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    estado: bool
    created_at: datetime
    updated_at: datetime
