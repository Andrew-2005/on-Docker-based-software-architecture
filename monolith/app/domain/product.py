from dataclasses import dataclass
from math import isfinite


class InvalidProduct(ValueError):
    pass


@dataclass(frozen=True)
class Product:
    name: str
    price: float
    id: int | None = None

    def __post_init__(self):
        name = self.name.strip()
        if not 1 <= len(name) <= 100:
            raise InvalidProduct("name must contain 1 to 100 characters")
        if not isfinite(self.price) or self.price <= 0:
            raise InvalidProduct("price must be a positive finite number")
        object.__setattr__(self, "name", name)
