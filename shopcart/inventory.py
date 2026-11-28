"""Stock levels per SKU."""

import logging

logger = logging.getLogger(__name__)


class OutOfStockError(Exception):
    """Raised when more units are requested than are in stock."""


class Inventory:
    """In-memory stock levels."""

    def __init__(self) -> None:
        self._stock: dict[str, int] = {}

    def add(self, sku: str, qty: int) -> None:
        """Add units of a SKU.

        Args:
            sku: Product code.
            qty: Units to add; must be positive.

        Raises:
            ValueError: If qty is not positive.
        """
        if qty <= 0:
            raise ValueError("qty must be positive")
        self._stock[sku] = self._stock.get(sku, 0) + qty

    def remove(self, sku: str, qty: int) -> None:
        """Take units of a SKU out of stock.

        Args:
            sku: Product code.
            qty: Units to remove; must be positive.

        Raises:
            ValueError: If qty is not positive.
            OutOfStockError: If fewer than qty units are in stock.
        """
        if qty <= 0:
            raise ValueError("qty must be positive")
        in_stock = self._stock.get(sku, 0)
        if qty > in_stock:
            raise OutOfStockError(f"requested {qty} x {sku}, only {in_stock} in stock")
        self._stock[sku] = in_stock - qty
        logger.debug("removed %d x %s", qty, sku)

    def available(self, sku: str) -> int:
        """Units of a SKU in stock (0 if unknown)."""
        return self._stock.get(sku, 0)
