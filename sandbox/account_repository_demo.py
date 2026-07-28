from decimal import Decimal

from core.database import Database
from finance.models.account import Account
from finance.models.account_type import AccountType
from finance.repositories.account_repository import AccountRepository


def print_title(title: str) -> None:
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def print_accounts(repository: AccountRepository) -> None:
    accounts = repository.get_all()

    if not accounts:
        print("No hay cuentas registradas.")
        return

    for account in accounts:
        print(account)
        print("-" * 40)


def main() -> None:

    database = Database("data/lifeos.db")
    repository = AccountRepository(database)

    repository.clear()

    # ==========================================================
    # CREATE
    # ==========================================================

    print_title("CREATE")

    nu_bank = Account(
        name="Nu Bank",
        account_type=AccountType.BANK,
        initial_balance=Decimal("40000")
    )

    repository.save(nu_bank)

    emergency_fund = Account(
        name="Fondo de emergencia",
        account_type=AccountType.BANK,
        initial_balance=Decimal("3000000"),
        parent_id=nu_bank.id
    )

    repository.save(emergency_fund)

    print("✓ Cuentas creadas correctamente.\n")

    print(nu_bank)
    print("-" * 40)
    print(emergency_fund)

    # ==========================================================
    # READ
    # ==========================================================

    print_title("READ BY ID")

    account_found = repository.get_by_id(emergency_fund.id)

    if account_found:
        print("✓ Cuenta encontrada.\n")
        print(account_found)
    else:
        print("✗ No se encontró la cuenta.")

    # ==========================================================
    # UPDATE
    # ==========================================================

    print_title("UPDATE")

    emergency_fund.rename("Fondo Emergencia")

    repository.update(emergency_fund)

    updated = repository.get_by_id(emergency_fund.id)

    if updated:
        print("✓ Cuenta actualizada.\n")
        print(updated)

    # ==========================================================
    # LIST
    # ==========================================================

    print_title("LIST ALL")

    print_accounts(repository)

    # ==========================================================
    # DELETE
    # ==========================================================

    print_title("DELETE")

    repository.delete(emergency_fund.id)

    deleted = repository.get_by_id(emergency_fund.id)

    if deleted is None:
        print("✓ Fondo eliminado correctamente.")
    else:
        print("✗ Error al eliminar el fondo.")

    # ==========================================================
    # LIST AGAIN
    # ==========================================================

    print_title("LIST AFTER DELETE")

    print_accounts(repository)


if __name__ == "__main__":
    main()