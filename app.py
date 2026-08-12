from core.database import Database

from finance.repositories.account_repository import AccountRepository
from finance.repositories.category_repository import CategoryRepository
from finance.repositories.transaction_repository import TransactionRepository
from finance.repositories.transfer_repository import (
    TransferRepository,
)

from finance.seed import seed

from ui.main_window import MainWindow


def main() -> None:

    # ==========================================================
    # DATABASE
    # ==========================================================

    database = Database("data/lifeos.db")

    # ==========================================================
    # REPOSITORIES
    # ==========================================================

    account_repository = AccountRepository(database)

    category_repository = CategoryRepository(database)

    transaction_repository = TransactionRepository(
        database,
        account_repository,
        category_repository,
    )

    transfer_repository = TransferRepository(
        database,
        account_repository,
    )

    # ==========================================================
    # INITIAL DATA
    # ==========================================================

    seed(
        account_repository,
        category_repository,
    )

    # ==========================================================
    # UI
    # ==========================================================

    app = MainWindow(
        account_repository=account_repository,
        category_repository=category_repository,
        transaction_repository=transaction_repository,
        transfer_repository=transfer_repository,
    )

    app.mainloop()


if __name__ == "__main__":
    main() 