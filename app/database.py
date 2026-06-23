from pymongo import AsyncMongoClient
from app.models.pedido import Pedido
from beanie import init_beanie
from os import getenv


async def initdb():
    client = AsyncMongoClient(getenv('MONGO_URL'))

    await init_beanie(
        database=client.pedidos,
        document_models=[Pedido]
    )
