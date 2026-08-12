from datetime import datetime
from decimal import Decimal

from core.database import Database
from finance.models.transaction import Transaction
from finance.repositories.account_repository import AccountRepository
from finance.repositories.category_repository import CategoryRepository


class TransactionRepository:

    def __init__(
        self,
        database: Database,
        account_repository: AccountRepository,
        category_repository: CategoryRepository,
    ) -> None:
        self.database = database
        self.account_repository = account_repository
        self.category_repository = category_repository

        self._create_table()

    def _create_table(self) -> None:
        with self.database.connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,

                    account_id INTEGER NOT NULL,
                    category_id INTEGER NOT NULL,

                    amount TEXT NOT NULL,
                    description TEXT NOT NULL,
                    date TEXT NOT NULL,

                    FOREIGN KEY(account_id) REFERENCES accounts(id),
                    FOREIGN KEY(category_id) REFERENCES categories(id)
                )
            """)

    def _row_to_transaction(self, row: tuple) -> Transaction:

        account = self.account_repository.get_by_id(row[1])
        category = self.category_repository.get_by_id(row[2])

        if account is None:
            raise ValueError(
                f"Account with ID {row[1]} does not exist."
            )

        if category is None:
            raise ValueError(
                f"Category with ID {row[2]} does not exist."
            )

        return Transaction(
            id=row[0],
            account=account,
            category=category,
            amount=Decimal(row[3]),
            transaction_type=category.transaction_type,
            description=row[4],
            date=datetime.fromisoformat(row[5]),
        )

    def _save_with_connection(
        self,
        conn,
        transaction: Transaction,
    ) -> None:

        if transaction.account.id is None:
            raise ValueError(
                "Account must be saved before creating a transaction."
            )

        if transaction.category.id is None:
            raise ValueError(
                "Category must be saved before creating a transaction."
            )

        cursor = conn.execute(
            """
            INSERT INTO transactions (
                account_id,
                category_id,
                amount,
                description,
                date
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                transaction.account.id,
                transaction.category.id,
                str(transaction.amount),
                transaction.description,
                transaction.date.isoformat(),
            ),
        )

        transaction.id = cursor.lastrowid


    def save(self, transaction: Transaction) -> None:

        with self.database.connect() as conn:

            self._save_with_connection(
                conn,
                transaction,
            )

            conn.commit()

    def get_by_id(self, transaction_id: int) -> Transaction | None:
        with self.database.connect() as conn:
            cursor = conn.execute(
                """
                SELECT
                    id,
                    account_id,
                    category_id,
                    amount,
                    description,
                    date
                FROM transactions
                WHERE id = ?
                """,
                (transaction_id,),
            )

            row = cursor.fetchone()

            if row is None:
                return None

            return self._row_to_transaction(row)

    def get_all(self) -> list[Transaction]:
        with self.database.connect() as conn:
            cursor = conn.execute(
                """
                SELECT
                    id,
                    account_id,
                    category_id,
                    amount,
                    description,
                    date
                FROM transactions
                ORDER BY date DESC
                """
            )

            return [
                self._row_to_transaction(row)
                for row in cursor.fetchall()
            ]

    def get_by_account(
        self,
        account_id: int,
    ) -> list[Transaction]:
        with self.database.connect() as conn:
            cursor = conn.execute(
                """
                SELECT
                    id,
                    account_id,
                    category_id,
                    amount,
                    description,
                    date
                FROM transactions
                WHERE account_id = ?
                ORDER BY date DESC
                """,
                (account_id,),
            )

            return [
                self._row_to_transaction(row)
                for row in cursor.fetchall()
            ]

    def update(self, transaction: Transaction) -> None:

        if transaction.id is None:
            raise ValueError(
                "Cannot update a transaction without an ID."
            )

        if transaction.account.id is None:
            raise ValueError(
                "Account must be saved before updating a transaction."
            )

        if transaction.category.id is None:
            raise ValueError(
                "Category must be saved before updating a transaction."
            )

        with self.database.connect() as conn:
            conn.execute(
                """
                UPDATE transactions
                SET
                    account_id = ?,
                    category_id = ?,
                    amount = ?,
                    description = ?,
                    date = ?
                WHERE id = ?
                """,
                (
                    transaction.account.id,
                    transaction.category.id,
                    str(transaction.amount),
                    transaction.description,
                    transaction.date.isoformat(),
                    transaction.id,
                ),
            )

            conn.commit()

    def delete(self, transaction_id: int) -> None:
        with self.database.connect() as conn:
            conn.execute(
                """
                DELETE FROM transactions
                WHERE id = ?
                """,
                (transaction_id,),
            )

            conn.commit()

    def clear(self) -> None:
        """
        Elimina todas las transacciones.
        Solo debe utilizarse para pruebas.
        """
        with self.database.connect() as conn:
            conn.execute("DELETE FROM transactions")
            conn.commit()