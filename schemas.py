from pydantic import BaseModel
from typing import Optional

class ClienteBase(BaseModel):
    nome: str
    email: str
    telefone: Optional[str] = None
    idade: Optional[int] = None

class ClienteCreate(ClienteBase):
    pass

class Cliente(ClienteBase):
    id: int

    class Config:
        orm_mode = True

class PratoBase(BaseModel):
    nome: str
    preco: float

class PratoCreate(PratoBase):
    pass

class Prato(PratoBase):
    id: int

    class Config:
        orm_mode = True

       
class ItemPedidoBase(BaseModel):
    prato_id: int
    quantidade: int

class ItemPedidoCreate(ItemPedidoBase):
    pass

class ItemPedido(ItemPedidoBase):
    id: int
    pedido_id: int

    class Config:
        orm_mode = True

class PedidoBase(BaseModel):
    cliente_id: int

class PedidoCreate(PedidoBase):
    itens: list[ItemPedidoCreate]

class Pedido(PedidoBase):
    id: int
    itens: list[ItemPedido]
    
    class Config:
        orm_mode = True