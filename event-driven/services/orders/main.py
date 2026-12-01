from uuid import uuid4

from confluent_kafka import KafkaException
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, PositiveInt

from services.broker import producer, publish, timestamp

app = FastAPI(title="Event-Driven Orders")
publisher = producer()


class OrderInput(BaseModel):
    userId: PositiveInt
    itemId: PositiveInt
    qty: PositiveInt


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/orders", status_code=201)
def create_order(body: OrderInput) -> dict[str, str]:
    order_id = str(uuid4())
    event = {
        "type": "OrderCreated",
        "orderId": order_id,
        **body.model_dump(),
        "ts": timestamp(),
    }
    try:
        publish(publisher, event)
    except (KafkaException, TimeoutError, BufferError) as error:
        raise HTTPException(status_code=503, detail="Kafka is unavailable") from error
    return {"id": order_id}
