from unittest.mock import Mock

import pytest

from app.application.products import CreateProduct, ListProducts, ProductRepository
from app.domain.product import InvalidProduct, Product


def test_create_uses_repository():
    repository = Mock(spec=ProductRepository)
    repository.create.return_value = 5
    assert CreateProduct(repository)("Desk", 199.9) == 5
    repository.create.assert_called_once_with(Product("Desk", 199.9))


def test_invalid_input_does_not_write():
    repository = Mock(spec=ProductRepository)
    with pytest.raises(InvalidProduct):
        CreateProduct(repository)("Desk", -2)
    repository.create.assert_not_called()


def test_list_uses_repository():
    repository = Mock(spec=ProductRepository)
    repository.list.return_value = [Product("Desk", 199.9, 5)]
    assert ListProducts(repository)() == [Product("Desk", 199.9, 5)]
