from datetime import datetime
from decimal import Decimal

from core.database import Database
from finance.models.transfer import Transfer
from finance.repositories.account_repository import (
    AccountRepository,
)


class TransferRepository:

    def __init__(
        self,
        database: Database,
        account_repository: AccountRepository,
    ) -> None:

        self.database = database
        self.account_repository = account_repository

        self._create_table()

    def _create_table(self) -> None:
        with self.database.connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS transfers (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    from_account_id INTEGER NOT NULL,
                    to_account_id INTEGER NOT NULL,
                    amount TEXT NOT NULL,
                    description TEXT NOT NULL,
                    date TEXT NOT NULL,
                    FOREIGN KEY(from_account_id)
                        REFERENCES accounts(id),
                    FOREIGN KEY(to_account_id)
                        REFERENCES accounts(id)
                )
            """)

    def _row_to_transfer(
        self,
        row: tuple,
    ) -> Transfer:

        from_account = (
            self.account_repository.get_by_id(row[1])
        )

        to_account = (
            self.account_repository.get_by_id(row[2])
        )

        if from_account is None or to_account is None:
            raise ValueError(
                "No se encontraron las cuentas de la transferencia."
            )

        return Transfer(
            id=row[0],
            from_account=from_account,
            to_account=to_account,
            amount=Decimal(row[3]),
            description=row[4],
            date=datetime.fromisoformat(row[5]),
        )

    def save(
        self,
        transfer: Transfer,
    ) -> None:

        with self.database.connect() as conn:

            cursor = conn.execute(
                """
                INSERT INTO transfers (
                    from_account_id,
                    to_account_id,
                    amount,
                    description,
                    date
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    transfer.from_account.id,
                    transfer.to_account.id,
                    str(transfer.amount),
                    transfer.description,
                    transfer.date.isoformat(),
                ),
            )

            transfer.id = cursor.lastrowid

            conn.commit()

    def get_all(self) -> list[Transfer]:

        with self.database.connect() as conn:

            cursor = conn.execute("""
                SELECT
                    id,
                    from_account_id,
                    to_account_id,
                    amount,
                    description,
                    date
                FROM transfers
                ORDER BY date DESC
            """)

            return [
                self._row_to_transfer(row)
                for row in cursor.fetchall()
            ]

    def get_by_id(
        self,
        transfer_id: int,
    ) -> Transfer | None:

        with self.database.connect() as conn:

            cursor = conn.execute(
                """
                SELECT
                    id,
                    from_account_id,
                    to_account_id,
                    amount,
                    description,
                    date
                FROM transfers
                WHERE id = ?
                """,
                (transfer_id,),
            )

            row = cursor.fetchone()

            if row is None:
                return None

            return self._row_to_transfer(row)

    def update(
        self,
        transfer: Transfer,
    ) -> None:

        if transfer.id is None:
            raise ValueError(
                "Cannot update a transfer without an ID."
            )

        with self.database.connect() as conn:

            conn.execute(
                """
                UPDATE transfers
                SET
                    from_account_id = ?,
                    to_account_id = ?,
                    amount = ?,
                    description = ?,
                    date = ?
                WHERE id = ?
                """,
                (
                    transfer.from_account.id,
                    transfer.to_account.id,
                    str(transfer.amount),
                    transfer.description,
                    transfer.date.isoformat(),
                    transfer.id,
                ),
            )

            conn.commit()

    def delete(
        self,
        transfer_id: int,
    ) -> None:

        with self.database.connect() as conn:

            conn.execute(
                """
                DELETE FROM transfers
                WHERE id = ?
                """,
                (transfer_id,),
            )

            conn.commit()

    def clear(self) -> None:
        """
        Elimina todos los registros de la tabla transfers.
        Solo debe utilizarse para pruebas.
        """

        with self.database.connect() as conn:

            conn.execute(
                "DELETE FROM transfers"
            )

            conn.commit()