from pydantic import BaseModel
from typing import Optional

class TabCreate(BaseModel):
    NumeroMesa: int
    pedidos: str
    adicional: Optional[str]
    situacao: bool

class TabResponse(BaseModel):
    id: int
    NumeroMesa: int
    pedidos: str
    adicional: Optional[str]
    situacao: bool
    

class Config:
    from_attributes = True #lê do ORM
    
