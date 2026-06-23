import json
import os
from confluent_kafka import Producer

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS")

_producer = None

def get_producer():
    global _producer
    if _producer is None:
        _producer = Producer({'bootstrap.servers': KAFKA_BOOTSTRAP_SERVERS})
    return _producer

def publish_event(pedido: dict):
    try:
        producer = get_producer()
        evento = {
            "evento": "PEDIDO_CRIADO",
            "payload": pedido
        }
        producer.produce(
            topic="pedidos-events",
            value=json.dumps(evento).encode('utf-8')
        )
        producer.flush()
    except Exception as e:
        print(f"[Kafka Erro] Falha ao emitir evento do pedido {pedido.get('id')}: {e}")