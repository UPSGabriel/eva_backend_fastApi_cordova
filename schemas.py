from pydantic import BaseModel
class VehiculoRequest(BaseModel):
    placa: str
    propietario: str
    marca: str
    fabricacion: int
    valor_comercial: float

class VehiculoResponse(VehiculoRequest):
    impuesto: float
    codigo_revision: str




























