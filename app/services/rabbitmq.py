import pika
from json import dumps
from os import getenv

RABBITMQ_URL = getenv("RABBITMQ_URL")

def send_rabbitmq(dados: dict):
    try:
        connection = pika.BlockingConnection(pika.ConnectionParameters(host=RABBITMQ_URL))
        channel = connection.channel()
        
        channel.queue_declare(queue="pedidos_criados", durable=True)
        
        mensagem = {
            "id": dados.get("id"),
            "status": dados.get("status")
        }
        
        channel.basic_publish(
            exchange="",
            routing_key="pedidos_criados",
            body=dumps(mensagem).encode("utf-8"),
            properties=pika.BasicProperties(
                delivery_mode=2, # Modo 2 garante que a mensagem seja salva no disco
            )
        )
        
        connection.close()
        
    except Exception as e:
        print(f"[RabbitMQ Erro] Falha ao enviar pedido {dados.get('id')}: {e}")