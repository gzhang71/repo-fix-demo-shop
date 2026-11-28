"""Prices and discounts. Money is always a Decimal rounded to cents."""

from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")


def to_cents(amount: Decimal) -> Decimal:
    """Round an amount to cents, half-up.

    Args:
        amount: Any Decimal amount.

    Returns:
        The amount rounded to two decimal places.
    """
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def apply_discount(price: Decimal, percent: int) -> Decimal:
    """Return the price after a percentage discount.

    Args:
        price: Original price.
        percent: Discount in percent, 0-100.

    Returns:
        The discounted price, rounded to cents.

    Raises:
        ValueError: If percent is outside 0-100 or price is negative.
    """
    if price < 0:
        raise ValueError("price must not be negative")
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return to_cents(price - price * percent / 100)
