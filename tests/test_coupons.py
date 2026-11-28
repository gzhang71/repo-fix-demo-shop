from datetime import date

from shopcart.coupons import Coupon, is_valid


def test_valid_before_expiry():
    assert is_valid(Coupon("SAVE10", 10, date(2026, 12, 31)), date(2026, 12, 1))


def test_invalid_after_expiry():
    assert not is_valid(Coupon("SAVE10", 10, date(2026, 12, 31)), date(2027, 1, 1))


def test_valid_on_expiry_day():
    assert is_valid(Coupon("SAVE10", 10, date(2026, 12, 31)), date(2026, 12, 31))
