from typing import Protocol

from app.domain.product import Product


class ProductRepository(Protocol):
    def create(self, product: Product) -> int: ...

    def list(self) -> list[Product]: ...


class CreateProduct:
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def __call__(self, name: str, price: float) -> int:
        return self.repository.create(Product(name=name, price=price))


class ListProducts:
    def __init__(self, repository: ProductRepository):
        self.repository = repository

    def __call__(self) -> list[Product]:
        return self.repository.list()
