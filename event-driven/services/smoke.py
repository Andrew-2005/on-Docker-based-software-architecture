import json
from time import monotonic
from urllib.request import Request, urlopen
from uuid import uuid4

from confluent_kafka import KafkaException, TopicPartition

from services.broker import TOPIC, consumer, producer, publish


def next_event(client, order_id, deadline):
    while monotonic() < deadline:
        message = client.poll(0.2)
        if message is None:
            continue
        if message.error() is not None:
            raise KafkaException(message.error())
        event = json.loads(message.value())
        if event["orderId"] == order_id:
            return event
    return None


def main():
    client = consumer(f"smoke-{uuid4()}")
    try:
        _, end = client.get_watermark_offsets(TopicPartition(TOPIC, 0), timeout=10)
        client.assign([TopicPartition(TOPIC, 0, end)])
        request = Request(
            "http://127.0.0.1:5002/orders",
            data=b'{"userId":1,"itemId":2,"qty":1}',
            headers={"Content-Type": "application/json"},
        )
        with urlopen(request, timeout=15) as response:
            assert response.status == 201
            order_id = json.load(response)["id"]

        deadline = monotonic() + 25
        events = [next_event(client, order_id, deadline) for _ in range(3)]
        kinds = [event["type"] if event else None for event in events]
        assert kinds == ["OrderCreated", "PaymentCaptured", "EmailSent"], kinds
        assert events[1]["amount"] == 100

        publish(producer(), events[0])
        replay = next_event(client, order_id, monotonic() + 5)
        assert replay == events[0], replay
        duplicate = next_event(client, order_id, monotonic() + 4)
        assert duplicate is None, duplicate
        print("OK: OrderCreated -> PaymentCaptured -> EmailSent; duplicate did not create a second payment")
        print(f"Order ID: {order_id}")
    finally:
        client.close()


if __name__ == "__main__":
    main()
