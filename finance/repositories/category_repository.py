from core.database import Database
from finance.models.category import Category
from finance.models.transaction_type import TransactionType


class CategoryRepository:

    def __init__(self, database: Database) -> None:
        self.database = database
        self._create_table()

    def _create_table(self) -> None:
        with self.database.connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS categories (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    transaction_type TEXT NOT NULL,
                    description TEXT NOT NULL,
                    UNIQUE(name, transaction_type)
                )
            """)

    def _row_to_category(self, row: tuple) -> Category:
        return Category(
            id=row[0],
            name=row[1],
            transaction_type=TransactionType(row[2]),
            description=row[3],
        )

    def save(self, category: Category) -> None:
        with self.database.connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO categories (
                    name,
                    transaction_type,
                    description
                )
                VALUES (?, ?, ?)
                """,
                (
                    category.name,
                    category.transaction_type.value,
                    category.description,
                ),
            )

            category.id = cursor.lastrowid
            conn.commit()

    def get_all(self) -> list[Category]:
        with self.database.connect() as conn:
            cursor = conn.execute("""
                SELECT
                    id,
                    name,
                    transaction_type,
                    description
                FROM categories
                ORDER BY transaction_type, name
            """)

            return [
                self._row_to_category(row)
                for row in cursor.fetchall()
            ]

    def get_by_id(self, category_id: int) -> Category | None:
        with self.database.connect() as conn:
            cursor = conn.execute(
                """
                SELECT
                    id,
                    name,
                    transaction_type,
                    description
                FROM categories
                WHERE id = ?
                """,
                (category_id,),
            )

            row = cursor.fetchone()

            if row is None:
                return None

            return self._row_to_category(row)

    def get_by_name(
        self,
        name: str,
        transaction_type: TransactionType,
    ) -> Category | None:

        with self.database.connect() as conn:

            cursor = conn.execute(
                """
                SELECT
                    id,
                    name,
                    transaction_type,
                    description
                FROM categories
                WHERE
                    name = ?
                    AND transaction_type = ?
                """,
                (
                    name,
                    transaction_type.value,
                ),
            )

            row = cursor.fetchone()

            if row is None:
                return None

            return self._row_to_category(row)

    def get_by_transaction_type(
        self,
        transaction_type: TransactionType,
    ) -> list[Category]:

        with self.database.connect() as conn:
            cursor = conn.execute(
                """
                SELECT
                    id,
                    name,
                    transaction_type,
                    description
                FROM categories
                WHERE transaction_type = ?
                ORDER BY name
                """,
                (transaction_type.value,),
            )

            return [
                self._row_to_category(row)
                for row in cursor.fetchall()
            ]

    def update(self, category: Category) -> None:
        if category.id is None:
            raise ValueError(
                "Cannot update a category without an ID."
            )

        with self.database.connect() as conn:
            conn.execute(
                """
                UPDATE categories
                SET
                    name = ?,
                    transaction_type = ?,
                    description = ?
                WHERE id = ?
                """,
                (
                    category.name,
                    category.transaction_type.value,
                    category.description,
                    category.id,
                ),
            )

            conn.commit()

    def delete(self, category_id: int) -> None:
        with self.database.connect() as conn:
            conn.execute(
                """
                DELETE FROM categories
                WHERE id = ?
                """,
                (category_id,),
            )

            conn.commit()

    def clear(self) -> None:
        """
        Elimina todas las categorías.
        Solo debe utilizarse para pruebas.
        """
        with self.database.connect() as conn:
            conn.execute("DELETE FROM categories")
            conn.commit()