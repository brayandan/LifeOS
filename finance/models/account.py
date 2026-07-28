from dataclasses import dataclass, field
from decimal import Decimal

from finance.models.account_type import AccountType
from finance.models.category import Category
from finance.models.transaction import Transaction
from finance.models.transaction_type import TransactionType


@dataclass(slots=True, kw_only=True)
class Account:
    """
    Representa una cuenta financiera del usuario.
    """

    id: int | None = None

    name: str
    account_type: AccountType

    currency: str = "COP"

    initial_balance: Decimal = field(
        default_factory=lambda: Decimal("0.00")
    )

    parent_id: int | None = None

    transactions: list[Transaction] = field(default_factory=list)

    @property
    def is_fund(self) -> bool:
        return self.parent_id is not None

    def is_bank(self) -> bool:
        return self.account_type == AccountType.BANK

    def is_cash(self) -> bool:
        return self.account_type == AccountType.CASH

    def is_credit_card(self) -> bool:
        return self.account_type == AccountType.CREDIT_CARD

    def rename(self, new_name: str) -> None:

        new_name = new_name.strip()

        if not new_name:
            raise ValueError("Account name cannot be empty.")

        self.name = new_name

    def add_transaction(
        self,
        amount: Decimal,
        transaction_type: TransactionType,
        category: Category,
        description: str = ""
    ) -> Transaction:

        transaction = Transaction(
            account=self,
            amount=amount,
            transaction_type=transaction_type,
            category=category,
            description=description
        )

        self.transactions.append(transaction)

        return transaction

    def transaction_count(self) -> int:
        return len(self.transactions)

    def balance(self) -> Decimal:

        balance = self.initial_balance

        for transaction in self.transactions:

            if transaction.transaction_type == TransactionType.INCOME:
                balance += transaction.amount

            elif transaction.transaction_type == TransactionType.EXPENSE:
                balance -= transaction.amount

        return balance

    def __str__(self) -> str:

        parent = self.parent_id if self.parent_id is not None else "Principal"

        return (
            f"ID: {self.id}\n"
            f"Cuenta: {self.name}\n"
            f"Tipo: {self.account_type.value}\n"
            f"Padre: {parent}\n"
            f"Moneda: {self.currency}\n"
            f"Saldo: {self.balance()} {self.currency}\n"
            f"Transacciones: {self.transaction_count()}"
        )