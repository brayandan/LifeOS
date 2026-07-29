import customtkinter as ctk
from decimal import Decimal

from finance.models.account import Account
from finance.models.transaction import Transaction
from finance.models.transaction_type import TransactionType
from finance.repositories.account_repository import AccountRepository
from finance.repositories.category_repository import CategoryRepository
from finance.repositories.transaction_repository import TransactionRepository


class TransactionDialog(ctk.CTkToplevel):

    def __init__(
        self,
        parent,
        account_repository: AccountRepository,
        category_repository: CategoryRepository,
        transaction_repository: TransactionRepository,
        transaction: Transaction | None = None,
    ) -> None:
        super().__init__(parent)

        self.account_repository = account_repository
        self.category_repository = category_repository
        self.transaction_repository = transaction_repository
        self.transaction = transaction

        self.accounts = self.account_repository.get_all()

        self.accounts_by_id = {
            account.id: account
            for account in self.accounts
        }

        self.accounts_by_name = {
            self._format_account_name(account): account
            for account in self.accounts
        }

        all_categories = self.category_repository.get_all()

        self.categories_by_name = {
            category.name: category
            for category in all_categories
        }

        self.income_categories = [
            category
            for category in all_categories
            if category.transaction_type == TransactionType.INCOME
        ]

        self.expense_categories = [
            category
            for category in all_categories
            if category.transaction_type == TransactionType.EXPENSE
        ]

        if self.transaction is None:
            self.title("Registrar transacción")
        else:
            self.title("Editar transacción")
        self.geometry("450x480")

        self.grab_set()

        self.create_widgets()

        if self.transaction is not None:
            self.load_transaction()

    def _format_account_name(self, account: Account) -> str:
        """
        Devuelve el nombre que se mostrará en el ComboBox.
        """

        if account.parent_id is None:
            return account.name

        parent = self.accounts_by_id.get(account.parent_id)

        if parent is None:
            return account.name

        return f"{parent.name} / {account.name}"

    def update_categories(self, choice: str) -> None:

        if choice == "Ingreso":
            categories = self.income_categories
        else:
            categories = self.expense_categories

        category_names = [
            category.name
            for category in categories
        ]

        self.category.configure(values=category_names)

        if category_names:
            self.category.set(category_names[0])


    def load_transaction(self) -> None:

        transaction = self.transaction

        if transaction is None:
            return

        if transaction.transaction_type == TransactionType.INCOME:
            self.transaction_type.set("Ingreso")
            self.update_categories("Ingreso")
        else:
            self.transaction_type.set("Gasto")
            self.update_categories("Gasto")

        self.account.set(
            self._format_account_name(transaction.account)
        )

        self.category.set(
            transaction.category.name
        )

        self.amount.insert(
            0,
            str(transaction.amount),
        )

        self.description.insert(
            0,
            transaction.description,
        )


    def create_widgets(self) -> None:

        title = ctk.CTkLabel(
            self,
            text=(
                "Nueva transacción"
                if self.transaction is None
                else "Editar transacción"
            ),
            font=("Segoe UI", 22, "bold"),
        )
        title.pack(pady=(20, 25))

        self.transaction_type = ctk.CTkComboBox(
            self,
            values=["Gasto", "Ingreso"],
            command=self.update_categories,
        )
        self.transaction_type.pack(fill="x", padx=30, pady=8)

        self.transaction_type.set("Gasto")

        account_names = [
            self._format_account_name(account)
            for account in self.accounts
        ]

        self.account = ctk.CTkComboBox(
            self,
            values=account_names,
        )
        self.account.pack(fill="x", padx=30, pady=8)

        self.category = ctk.CTkComboBox(
            self,
            values=[],
        )
        self.category.pack(fill="x", padx=30, pady=8)

        self.update_categories("Gasto")

        self.amount = ctk.CTkEntry(
            self,
            placeholder_text="Monto",
        )
        self.amount.pack(fill="x", padx=30, pady=8)

        self.description = ctk.CTkEntry(
            self,
            placeholder_text="Descripción",
        )
        self.description.pack(fill="x", padx=30, pady=8)

        self.save_button = ctk.CTkButton(
            self,
            text=(
                "Guardar"
                if self.transaction is None
                else "Actualizar"
            ),
            command=self.save_transaction,
        )
        self.save_button.pack(pady=30)

    def save_transaction(self) -> None:

        amount_text = self.amount.get().strip()

        if not amount_text:
            print("Debe ingresar un monto.")
            return

        try:
            amount = Decimal(amount_text)
        except Exception:
            print("Monto inválido.")
            return

        if amount <= 0:
            print("El monto debe ser mayor que cero.")
            return

        account = self.accounts_by_name[self.account.get()]
        category = self.categories_by_name[self.category.get()]

        if self.transaction is None:

            transaction = Transaction(
                account=account,
                amount=amount,
                transaction_type=category.transaction_type,
                category=category,
                description=self.description.get().strip(),
            )

            self.transaction_repository.save(transaction)

            print()
            print("================================")
            print("Transacción guardada correctamente")
            print(transaction)
            print(f"ID asignado: {transaction.id}")
            print("================================")

        else:

            self.transaction.account = account
            self.transaction.category = category
            self.transaction.transaction_type = (
                category.transaction_type
            )
            self.transaction.amount = amount
            self.transaction.description = (
                self.description.get().strip()
            )

            self.transaction_repository.update(
                self.transaction
            )

            print()
            print("================================")
            print("Transacción actualizada")
            print(self.transaction)
            print("================================")

        self.destroy()