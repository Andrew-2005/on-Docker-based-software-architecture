import pytest

from app.domain.product import InvalidProduct, Product


@pytest.mark.parametrize(
    ("name", "price"),
    [("", 1), ("   ", 1), ("x" * 101, 1), ("Desk", 0), ("Desk", -1), ("Desk", float("inf"))],
)
def test_rejects_invalid_product(name, price):
    with pytest.raises(InvalidProduct):
        Product(name, price)


def test_normalizes_name():
    assert Product(" Desk ", 10).name == "Desk"
