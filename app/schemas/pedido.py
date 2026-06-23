from pydantic import BaseModel, Field
from typing import Optional


class PedidoRequest(BaseModel):
    cliente: str = Field(..., min_length=1, description="Insira o nome corretamente")
    nome: str = Field(..., min_length=1, description="Insira o produto corretamente")
    quantidade: int = Field(..., gt=0, description="Insira uma quantidade maior que zero")
    status: Optional[str] = Field(default="PENDENTE")
    class Config():
        from_attributes = True

class PedidoResponse(PedidoRequest):
    id: str    
