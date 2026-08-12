import customtkinter as ctk
from finance.repositories.account_repository import (
    AccountRepository,
)
from finance.repositories.transfer_repository import (
    TransferRepository,
)
from finance.repositories.category_repository import (
    CategoryRepository,
)

from finance.repositories.transaction_repository import (
    TransactionRepository,
)
from decimal import Decimal

from finance.models.transaction import Transaction
from finance.models.transfer import Transfer
from finance.models.transaction_type import TransactionType

class TransferDialog(ctk.CTkToplevel):

    def __init__(
        self,
        parent,
        account_repository: AccountRepository,
        category_repository: CategoryRepository,
        transaction_repository: TransactionRepository,
        transfer_repository: TransferRepository,
    ) -> None:
        super().__init__(parent)

        self.account_repository = account_repository
        self.category_repository = category_repository
        self.transaction_repository = transaction_repository
        self.transfer_repository = transfer_repository

        self.accounts = self.account_repository.get_all()

        self.accounts_by_id = {
            account.id: account
            for account in self.accounts
        }

        self.accounts_by_name = {
            self._format_account_name(account): account
            for account in self.accounts
        }

        self.title("Transferir dinero")
        self.geometry("450x480")

        self.grab_set()

        self.create_widgets()

    def create_widgets(self) -> None:

        title = ctk.CTkLabel(
            self,
            text="Nueva transferencia",
            font=("Segoe UI", 22, "bold"),
        )
        title.pack(pady=(20, 25))

        account_names = [
            self._format_account_name(account)
            for account in self.accounts
        ]

        self.from_account = ctk.CTkComboBox(
            self,
            values=account_names,
        )
        
        self.from_account.pack(
            fill="x",
            padx=30,
            pady=8,
        )

        self.to_account = ctk.CTkComboBox(
            self,
            values=account_names,
        )
        self.to_account.pack(
            fill="x",
            padx=30,
            pady=8,
        )

        self.amount = ctk.CTkEntry(
            self,
            placeholder_text="Monto",
        )
        self.amount.pack(
            fill="x",
            padx=30,
            pady=8,
        )

        self.description = ctk.CTkEntry(
            self,
            placeholder_text="Descripción",
        )
        self.description.pack(
            fill="x",
            padx=30,
            pady=8,
        )

        self.transfer_button = ctk.CTkButton(
            self,
            text="Transferir",
            command=self.save_transfer,
        )
        self.transfer_button.pack(
            pady=30,
        )


    def _format_account_name(self, account) -> str:

        if account.parent_id is None:
            return account.name

        parent = self.accounts_by_id.get(account.parent_id)

        if parent is None:
            return account.name

        return f"{parent.name} / {account.name}"

    def save_transfer(self) -> None:

        from_account = self.accounts_by_name[
            self.from_account.get()
        ]

        to_account = self.accounts_by_name[
            self.to_account.get()
        ]

        if from_account.id == to_account.id:
            print("Las cuentas deben ser diferentes.")
            return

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

        description = self.description.get().strip()

        expense_category = (
            self.category_repository.get_by_name(
                "Transferencia (Salida)",
                TransactionType.EXPENSE,
            )
        )

        income_category = (
            self.category_repository.get_by_name(
                "Transferencia (Entrada)",
                TransactionType.INCOME,
            )
        )

        if expense_category is None or income_category is None:
            print("No existen las categorías de transferencia.")
            return

        if expense_category.transaction_type != TransactionType.EXPENSE:
            print("La categoría de salida no es de tipo gasto.")
            return

        if income_category.transaction_type != TransactionType.INCOME:
            print("La categoría de entrada no es de tipo ingreso.")
            return

        self.transfer_button.configure(
            state="disabled"
        )

        expense_transaction = Transaction(
            account=from_account,
            amount=amount,
            transaction_type=TransactionType.EXPENSE,
            category=expense_category,
            description=description,
        )

        income_transaction = Transaction(
            account=to_account,
            amount=amount,
            transaction_type=TransactionType.INCOME,
            category=income_category,
            description=description,
        )

        transfer = Transfer(
            from_account=from_account,
            to_account=to_account,
            amount=amount,
            description=description,
        )

        conn = self.transaction_repository.database.connect()

        try:

            self.transaction_repository._save_with_connection(
                conn,
                expense_transaction,
            )

            self.transaction_repository._save_with_connection(
                conn,
                income_transaction,
            )

            transfer.expense_transaction_id = (
                expense_transaction.id
            )

            transfer.income_transaction_id = (
                income_transaction.id
            )

            self.transfer_repository._save_with_connection(
                conn,
                transfer,
            )

            conn.commit()

        except Exception as error:

            conn.rollback()

            print("Error al realizar la transferencia.")
            print(error)

            self.transfer_button.configure(
                state="normal"
            )

            return

        finally:

            try:
                conn.close()
            except Exception:
                pass

        print()
        print("================================")
        print("Transferencia realizada correctamente")
        print(expense_transaction)
        print(income_transaction)
        print(transfer)
        print("================================")

        self.destroy()