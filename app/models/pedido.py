from beanie import Document, Indexed



class Pedido(Document):
    cliente: str
    nome: str
    quantidade: int
    status: str = "PENDENTE"

    class Config:
        name = "pedidos"