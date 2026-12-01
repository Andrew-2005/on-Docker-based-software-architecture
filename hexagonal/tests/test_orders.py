from unittest.mock import Mock
from uuid import UUID

import pytest

from core.orders import CreateOrder, GetOrder, InvalidOrder, Order, OrderRepository


@pytest.mark.parametrize(("sku", "qty"), [("", 1), ("ABC", 0), ("ABC", -1), ("ABC", True)])
def test_invalid_order_does_not_write(sku, qty):
    repository = Mock(spec=OrderRepository)
    with pytest.raises(InvalidOrder):
        CreateOrder(repository)(sku, qty)
    repository.create.assert_not_called()


def test_create_passes_order_to_port():
    repository = Mock(spec=OrderRepository)
    repository.create.side_effect = lambda order: order.id
    order_id = CreateOrder(repository)(" ABC ", 2)
    assert str(UUID(order_id)) == order_id
    repository.create.assert_called_once_with(Order(order_id, "ABC", 2))


def test_get_uses_port_and_preserves_missing_result():
    repository = Mock(spec=OrderRepository)
    repository.get_by_id.side_effect = [Order("sample", "ABC", 2), None]
    get_order = GetOrder(repository)
    assert get_order("sample") == Order("sample", "ABC", 2)
    assert get_order("missing") is None
