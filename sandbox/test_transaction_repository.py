from decimal import Decimal

from core.database import Database
from finance.models.account import Account
from finance.models.account_type import AccountType
from finance.models.category import Category
from finance.models.transaction import Transaction
from finance.models.transaction_type import TransactionType

from finance.repositories.account_repository import AccountRepository
from finance.repositories.category_repository import CategoryRepository
from finance.repositories.transaction_repository import (
    TransactionRepository,
)


def print_title(title: str) -> None:
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def print_transactions(transactions: list[Transaction]) -> None:

    if not transactions:
        print("No hay transacciones registradas.")
        return

    for transaction in transactions:
        print(transaction)


def main() -> None:

    database = Database("data/lifeos.db")

    account_repository = AccountRepository(database)
    category_repository = CategoryRepository(database)
    transaction_repository = TransactionRepository(
        database,
        account_repository,
        category_repository,
    )

    transaction_repository.clear()
    account_repository.clear()
    category_repository.clear()

    # ==========================================================
    # CREATE ACCOUNT
    # ==========================================================

    account = Account(
        name="Nequi",
        account_type=AccountType.BANK,
        currency="COP",
        initial_balance=Decimal("1000000"),
    )

    account_repository.save(account)

    # ==========================================================
    # CREATE CATEGORY
    # ==========================================================

    category = Category(
        name="Comida",
        transaction_type=TransactionType.EXPENSE,
        description="Gastos de alimentación",
    )

    category_repository.save(category)

    # ==========================================================
    # CREATE TRANSACTION
    # ==========================================================

    print_title("CREATE")

    transaction = Transaction(
        account=account,
        amount=Decimal("35000"),
        transaction_type=TransactionType.EXPENSE,
        category=category,
        description="Almuerzo",
    )

    transaction_repository.save(transaction)

    print(transaction)

    # ==========================================================
    # READ
    # ==========================================================

    print_title("READ BY ID")

    transaction_found = transaction_repository.get_by_id(
        transaction.id
    )

    print(transaction_found)

    # ==========================================================
    # UPDATE
    # ==========================================================

    print_title("UPDATE")

    transaction.amount = Decimal("42000")
    transaction.description = "Almuerzo con bebida"

    transaction_repository.update(transaction)

    updated = transaction_repository.get_by_id(transaction.id)

    print(updated)

    # ==========================================================
    # GET BY ACCOUNT
    # ==========================================================

    print_title("GET BY ACCOUNT")

    transactions = transaction_repository.get_by_account(
        account.id
    )

    print_transactions(transactions)

    # ==========================================================
    # LIST ALL
    # ==========================================================

    print_title("LIST ALL")

    print_transactions(
        transaction_repository.get_all()
    )

    # ==========================================================
    # DELETE
    # ==========================================================

    print_title("DELETE")

    transaction_repository.delete(transaction.id)

    deleted = transaction_repository.get_by_id(transaction.id)

    if deleted is None:
        print("✓ Transacción eliminada correctamente.")
    else:
        print("✗ La transacción sigue existiendo.")

    # ==========================================================
    # LIST AFTER DELETE
    # ==========================================================

    print_title("LIST AFTER DELETE")

    print_transactions(
        transaction_repository.get_all()
    )


if __name__ == "__main__":
    main()