"""Shopping carts."""

from dataclasses import dataclass
from decimal import Decimal

from shopcart.pricing import to_cents


@dataclass(frozen=True)
class LineItem:
    """One product line in a cart."""

    sku: str
    unit_price: Decimal
    qty: int = 1

    @property
    def total(self) -> Decimal:
        return to_cents(self.unit_price * self.qty)


class Cart:
    """A customer's cart. Each cart starts empty unless items are given."""

    def __init__(self, items: list[LineItem] | None = None) -> None:
        self.items = list(items) if items else []

    def add(self, item: LineItem) -> None:
        """Add a line item to this cart."""
        self.items.append(item)

    def subtotal(self) -> Decimal:
        """Sum of all line totals."""
        return to_cents(sum((i.total for i in self.items), Decimal("0")))
