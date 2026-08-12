from datetime import datetime
from decimal import Decimal

from finance.models.account import Account


class Transfer:

    def __init__(
        self,
        from_account: Account,
        to_account: Account,
        amount: Decimal,
        description: str = "",
        expense_transaction_id: int | None = None,
        income_transaction_id: int | None = None,
        date: datetime | None = None,
        id: int | None = None,
    ) -> None:

        self.id = id
        self.from_account = from_account
        self.to_account = to_account
        self.amount = amount
        self.description = description

        self.expense_transaction_id = (
            expense_transaction_id
        )
        self.income_transaction_id = (
            income_transaction_id
        )
        self.date = date or datetime.now()

    def __repr__(self) -> str:

        return (
            "Transfer("
            f"id={self.id}, "
            f"from_account={self.from_account.name}, "
            f"to_account={self.to_account.name}, "
            f"amount={self.amount}, "
            f"description='{self.description}', "
            f"expense_transaction_id={self.expense_transaction_id}, "
            f"income_transaction_id={self.income_transaction_id}, "
            f"date={self.date}"
            ")"
        )