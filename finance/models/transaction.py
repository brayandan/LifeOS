from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from finance.models.category import Category

if TYPE_CHECKING:
    from finance.models.account import Account
    from finance.models.transaction_type import TransactionType


@dataclass(slots=True, kw_only=True)
class Transaction:
    """
    Representa un movimiento financiero.
    """

    id: int | None = None

    account: "Account"
    amount: Decimal
    transaction_type: "TransactionType"
    category: Category

    description: str = ""
    date: datetime = field(default_factory=datetime.now)

    def __str__(self) -> str:
        formatted_date = self.date.strftime("%Y-%m-%d %H:%M:%S")

        return (
            f"{formatted_date} | "
            f"{self.transaction_type.value:<7} | "
            f"{self.amount} {self.account.currency} | "
            f"{self.category} | "
            f"{self.description}"
        )