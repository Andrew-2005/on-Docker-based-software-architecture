import json
from datetime import UTC, datetime
from os import getenv

from confluent_kafka import Consumer, KafkaException, Producer

TOPIC = "orders.events"
BOOTSTRAP_SERVERS = getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")


def timestamp() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


def producer() -> Producer:
    return Producer({
        "bootstrap.servers": BOOTSTRAP_SERVERS,
        "enable.idempotence": True,
        "message.timeout.ms": 8000,
    })


def consumer(group: str) -> Consumer:
    return Consumer({
        "bootstrap.servers": BOOTSTRAP_SERVERS,
        "group.id": group,
        "auto.offset.reset": "earliest",
        "enable.auto.commit": False,
    })


def publish(client: Producer, event: dict) -> None:
    delivery = []
    client.produce(
        TOPIC,
        key=event["orderId"],
        value=json.dumps(event).encode(),
        on_delivery=lambda error, _message: delivery.append(error),
    )
    client.flush(10)
    if not delivery:
        raise TimeoutError(f"Kafka did not confirm {event['type']}")
    if delivery[0] is not None:
        raise KafkaException(delivery[0])


def consume(group, event_type, handle):
    client = consumer(group)
    client.subscribe([TOPIC])
    try:
        while True:
            message = client.poll(1)
            if message is None:
                continue
            if message.error() is not None:
                raise KafkaException(message.error())
            event = json.loads(message.value())
            if event["type"] == event_type:
                handle(event)
            client.commit(message=message, asynchronous=False)
    finally:
        client.close()
