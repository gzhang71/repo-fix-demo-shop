from decimal import Decimal

import pytest

from shopcart.pricing import apply_discount, to_cents


def test_to_cents_rounds_half_up():
    assert to_cents(Decimal("1.005")) == Decimal("1.01")


def test_no_discount():
    assert apply_discount(Decimal("19.99"), 0) == Decimal("19.99")


def test_ten_percent_discount():
    assert apply_discount(Decimal("50.00"), 10) == Decimal("45.00")


def test_rejects_bad_percent():
    with pytest.raises(ValueError):
        apply_discount(Decimal("10"), 120)
