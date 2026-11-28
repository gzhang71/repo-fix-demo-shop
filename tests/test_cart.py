from decimal import Decimal

from shopcart.cart import Cart, LineItem


def test_subtotal():
    cart = Cart()
    cart.add(LineItem("mug", Decimal("8.50"), 2))
    cart.add(LineItem("tee", Decimal("15.00")))
    assert cart.subtotal() == Decimal("32.00")
