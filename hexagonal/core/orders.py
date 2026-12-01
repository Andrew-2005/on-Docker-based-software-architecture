from dataclasses import dataclass
from typing import Protocol
from uuid import uuid4


class InvalidOrder(ValueError):
    pass


@dataclass(frozen=True)
class Order:
    id: str
    sku: str
    qty: int

    def __post_init__(self):
        sku = self.sku.strip()
        if not sku or "\x00" in sku:
            raise InvalidOrder("sku must contain a valid product code")
        if type(self.qty) is not int or self.qty <= 0:
            raise InvalidOrder("qty must be a positive integer")
        object.__setattr__(self, "sku", sku)


class OrderRepository(Protocol):
    def create(self, order: Order) -> str: ...

    def get_by_id(self, order_id: str) -> Order | None: ...


class CreateOrder:
    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def __call__(self, sku: str, qty: int) -> str:
        return self.repository.create(Order(id=str(uuid4()), sku=sku, qty=qty))


class GetOrder:
    def __init__(self, repository: OrderRepository):
        self.repository = repository

    def __call__(self, order_id: str) -> Order | None:
        return self.repository.get_by_id(order_id)
