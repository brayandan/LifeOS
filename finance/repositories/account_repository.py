from decimal import Decimal

from core.database import Database
from finance.models.account import Account
from finance.models.account_type import AccountType


class AccountRepository:

    def __init__(self, database: Database) -> None:
        self.database = database
        self._create_table()

    def _create_table(self) -> None:
        with self.database.connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS accounts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    account_type TEXT NOT NULL,
                    currency TEXT NOT NULL,
                    initial_balance TEXT NOT NULL,
                    parent_id INTEGER,
                    FOREIGN KEY(parent_id) REFERENCES accounts(id)
                )
            """)

    def _row_to_account(self, row: tuple) -> Account:
        return Account(
            id=row[0],
            name=row[1],
            account_type=AccountType(row[2]),
            currency=row[3],
            initial_balance=Decimal(row[4]),
            parent_id=row[5],
        )

    def save(self, account: Account) -> None:
        with self.database.connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO accounts (
                    name,
                    account_type,
                    currency,
                    initial_balance,
                    parent_id
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    account.name,
                    account.account_type.value,
                    account.currency,
                    str(account.initial_balance),
                    account.parent_id,
                ),
            )

            account.id = cursor.lastrowid
            conn.commit()

    def get_all(self) -> list[Account]:
        with self.database.connect() as conn:
            cursor = conn.execute("""
                SELECT
                    id,
                    name,
                    account_type,
                    currency,
                    initial_balance,
                    parent_id
                FROM accounts
                ORDER BY id
            """)

            return [
                self._row_to_account(row)
                for row in cursor.fetchall()
            ]

    def get_by_id(self, account_id: int) -> Account | None:
        with self.database.connect() as conn:
            cursor = conn.execute(
                """
                SELECT
                    id,
                    name,
                    account_type,
                    currency,
                    initial_balance,
                    parent_id
                FROM accounts
                WHERE id = ?
                """,
                (account_id,),
            )

            row = cursor.fetchone()

            if row is None:
                return None

            return self._row_to_account(row)

    def update(self, account: Account) -> None:
        if account.id is None:
            raise ValueError(
                "Cannot update an account without an ID."
            )

        with self.database.connect() as conn:
            conn.execute(
                """
                UPDATE accounts
                SET
                    name = ?,
                    account_type = ?,
                    currency = ?,
                    initial_balance = ?,
                    parent_id = ?
                WHERE id = ?
                """,
                (
                    account.name,
                    account.account_type.value,
                    account.currency,
                    str(account.initial_balance),
                    account.parent_id,
                    account.id,
                ),
            )

            conn.commit()

    def delete(self, account_id: int) -> None:
        with self.database.connect() as conn:
            conn.execute(
                """
                DELETE FROM accounts
                WHERE id = ?
                """,
                (account_id,),
            )

            conn.commit()

    def clear(self) -> None:
        """
        Elimina todos los registros de la tabla accounts.
        Solo debe utilizarse para pruebas.
        """
        with self.database.connect() as conn:
            conn.execute("DELETE FROM accounts")
            conn.commit()