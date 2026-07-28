from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from finance.models.transaction_type import TransactionType


@dataclass(slots=True, kw_only=True)
class Category:
    """
    Representa una categoría para clasificar transacciones.
    """

    id: int | None = None

    name: str
    transaction_type: "TransactionType"
    description: str = ""

    def rename(self, new_name: str) -> None:
        new_name = new_name.strip()

        if not new_name:
            raise ValueError("Category name cannot be empty.")

        self.name = new_name

    def __str__(self) -> str:
        return self.name