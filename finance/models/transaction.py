from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal
from typing import TYPE_CHECKING

from finance.models.category import Category

if TYPE_CHECKING:
    from finance.models.account import Account
    from finance.models.transaction_type import TransactionType


@dataclass(slots=True)
class Transaction:
    """
    Representa un movimiento financiero.
    """

    account: "Account"
    amount: Decimal
    transaction_type: "TransactionType"
    category: Category
    description: str = ""
    created_at: datetime = field(default_factory=datetime.now)

    def __str__(self) -> str:
        date = self.created_at.strftime("%Y-%m-%d")

        return (
            f"{date} | "
            f"{self.transaction_type.value:<7} | "
            f"{self.amount} {self.account.currency} | "
            f"{self.category} | "
            f"{self.description}"
        )