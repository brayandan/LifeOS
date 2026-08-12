from decimal import Decimal

from finance.models.account import Account
from finance.models.account_type import AccountType
from finance.models.category import Category
from finance.models.transaction_type import TransactionType
from finance.repositories.account_repository import AccountRepository
from finance.repositories.category_repository import CategoryRepository


def seed(
    account_repository: AccountRepository,
    category_repository: CategoryRepository,
) -> None:
    """
    Crea la información inicial de LifeOS.
    Solo se ejecuta cuando la base de datos está vacía.
    """

    if account_repository.get_all():
        return

    # ==========================================================
    # CUENTAS
    # ==========================================================

    # Nu Bank
    nu_bank = Account(
        name="Nu Bank",
        account_type=AccountType.BANK,
        initial_balance=Decimal("0.00"),
    )
    account_repository.save(nu_bank)

    nu_available = Account(
        name="Disponible",
        account_type=AccountType.BANK,
        initial_balance=Decimal("40000"),
        parent_id=nu_bank.id,
    )
    account_repository.save(nu_available)

    nu_goal = Account(
        name="Meta Diciembre",
        account_type=AccountType.BANK,
        initial_balance=Decimal("3000000"),
        parent_id=nu_bank.id,
    )
    account_repository.save(nu_goal)

    # ----------------------------------------------------------

    # Nequi
    nequi = Account(
        name="Nequi",
        account_type=AccountType.BANK,
        initial_balance=Decimal("0.00"),
    )
    account_repository.save(nequi)

    nequi_available = Account(
        name="Disponible",
        account_type=AccountType.BANK,
        initial_balance=Decimal("0.00"),
        parent_id=nequi.id,
    )
    account_repository.save(nequi_available)

    # ----------------------------------------------------------

    # RappiCard
    rappi = Account(
        name="RappiCard",
        account_type=AccountType.CREDIT_CARD,
        initial_balance=Decimal("0.00"),
    )
    account_repository.save(rappi)

    # ==========================================================
    # CATEGORÍAS DE INGRESO
    # ==========================================================

    income_categories = [
        "Salario",
        "Regalo",
        "Reembolso",
        "Inversiones",
        "Transferencia (Entrada)",
    ]

    for name in income_categories:
        category_repository.save(
            Category(
                name=name,
                transaction_type=TransactionType.INCOME,
            )
        )

    # ==========================================================
    # CATEGORÍAS DE GASTO
    # ==========================================================

    expense_categories = [
        "Alimentación",
        "Transporte",
        "Vivienda",
        "Compras",
        "Salud",
        "Ocio",
        "Salidas",
        "Suscripciones",
        "Educación",
        "Mascotas",
        "Regalos",
        "Transferencia (Salida)",
    ]

    for name in expense_categories:
        category_repository.save(
            Category(
                name=name,
                transaction_type=TransactionType.EXPENSE,
            )
        )