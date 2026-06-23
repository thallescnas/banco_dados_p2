from fastapi import APIRouter, status
from app.schemas.pedido import PedidoRequest, PedidoResponse
from app.models.pedido import Pedido
from app.services.kafka import get_producer, publish_event
from app.services.rabbitmq import send_rabbitmq



router = APIRouter(prefix="/pedidos")


@router.post("/", response_model=PedidoResponse ,status_code=status.HTTP_201_CREATED)
async def criar_pedido(pedido: PedidoRequest):
    pd = Pedido(**pedido.model_dump())

    await pd.insert()

    response = pedido.model_dump()
    response["id"] = str(pd.id)

    send_rabbitmq(response)
    publish_event(response)

    return response
    

@router.get("/", response_model=list[Pedido], status_code=status.HTTP_200_OK)
async def list_pedidos():
    return await Pedido.find_all().to_list()