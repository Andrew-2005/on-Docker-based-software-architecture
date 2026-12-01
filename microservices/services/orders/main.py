from itertools import count

from fastapi import FastAPI
from pydantic import BaseModel, PositiveInt

app = FastAPI(title="Orders")
ids = count(1)
orders = {}


class OrderInput(BaseModel):
    userId: PositiveInt
    itemId: PositiveInt
    qty: PositiveInt


@app.post("/orders", status_code=201)
def create_order(body: OrderInput) -> dict[str, int]:
    order_id = next(ids)
    orders[order_id] = body
    return {"id": order_id}
