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
    ) -> None:
        super().__init__(parent)

        self.account_repository = account_repository
        self.category_repository = category_repository
        self.transaction_repository = transaction_repository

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

        self.title("Registrar transacción")
        self.geometry("450x480")

        self.grab_set()

        self.create_widgets()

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

    def create_widgets(self) -> None:

        title = ctk.CTkLabel(
            self,
            text="Nueva transacción",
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
            text="Guardar",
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