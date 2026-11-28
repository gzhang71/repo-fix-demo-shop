"""Coupon codes."""

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Coupon:
    """A discount code that can be used up to and including its expiry date."""

    code: str
    percent: int
    expires: date


def is_valid(coupon: Coupon, today: date) -> bool:
    """Whether a coupon can be used on a given day.

    Args:
        coupon: The coupon.
        today: The day of use.

    Returns:
        True if today is on or before the coupon's expiry date.
    """
    return today <= coupon.expires
