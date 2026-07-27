from decimal import Decimal

from finance.models.account import Account
from finance.models.account_type import AccountType
from finance.models.category import Category
from finance.models.transaction_type import TransactionType


def main():

    account = Account(
        name="Caja Social",
        account_type=AccountType.BANK
    )

    # Categorías
    food = Category("Comida")
    salary = Category("Salario")

    # Transacciones
    account.add_transaction(
        amount=Decimal("35000"),
        transaction_type=TransactionType.EXPENSE,
        category=food,
        description="Almuerzo"
    )

    account.add_transaction(
        amount=Decimal("1200000"),
        transaction_type=TransactionType.INCOME,
        category=salary,
        description="Salario"
    )

    # Información de la cuenta
    print(account)

    print()
    print("Número de transacciones:", account.transaction_count())

    print()
    print("Balance:", account.balance())

    print()
    print("Transacciones:")
    for transaction in account.transactions:
        print(transaction)

    print()
    print("¿Es cuenta bancaria?:", account.is_bank())
    print("¿Es tarjeta de crédito?:", account.is_credit_card())

    account.rename("Caja Social Principal")

    print()
    print(account)


if __name__ == "__main__":
    main()