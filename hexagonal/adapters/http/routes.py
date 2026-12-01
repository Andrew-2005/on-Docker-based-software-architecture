from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, StrictInt

from core.orders import CreateOrder, GetOrder, InvalidOrder


class OrderInput(BaseModel):
    sku: str
    qty: StrictInt


class OrderOutput(OrderInput):
    id: str


class CreatedOrder(BaseModel):
    id: str


def order_routes(create_order: CreateOrder, get_order: GetOrder) -> APIRouter:
    router = APIRouter()

    @router.post("/orders", status_code=201, response_model=CreatedOrder)
    def create(body: OrderInput):
        try:
            return CreatedOrder(id=create_order(body.sku, body.qty))
        except InvalidOrder as error:
            raise HTTPException(status_code=422, detail=str(error)) from error

    @router.get("/orders/{order_id}", response_model=OrderOutput)
    def get(order_id: str):
        order = get_order(order_id)
        if order is None:
            raise HTTPException(status_code=404, detail="Order not found")
        return OrderOutput(id=order.id, sku=order.sku, qty=order.qty)

    return router
