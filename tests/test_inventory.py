import pytest

from shopcart.inventory import Inventory, OutOfStockError


def test_add_and_remove():
    inv = Inventory()
    inv.add("mug", 5)
    inv.remove("mug", 2)
    assert inv.available("mug") == 3


def test_cannot_remove_more_than_in_stock():
    inv = Inventory()
    inv.add("mug", 1)
    with pytest.raises(OutOfStockError):
        inv.remove("mug", 2)
    assert inv.available("mug") == 1
