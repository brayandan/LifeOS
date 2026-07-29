from tkinter import ttk

import customtkinter as ctk

from finance.repositories.transaction_repository import TransactionRepository


class TransactionTable(ctk.CTkFrame):

    def __init__(
        self,
        parent,
        transaction_repository: TransactionRepository,
    ) -> None:
        super().__init__(parent)

        self.transaction_repository = transaction_repository

        self.selection_callback = None

        self.create_widgets()
        self.load_transactions()


    def create_widgets(self) -> None:
        columns = (
            "date",
            "account",
            "category",
            "type",
            "amount",
            "description",
        )

        self.tree = ttk.Treeview(
            self,
            columns=columns,
            show="headings",
            height=8,
        )
        self.tree.bind(
            "<<TreeviewSelect>>",
            self._on_selection_changed,
        )

        self.tree.heading("date", text="Fecha")
        self.tree.heading("account", text="Cuenta")
        self.tree.heading("category", text="Categoría")
        self.tree.heading("type", text="Tipo")
        self.tree.heading("amount", text="Monto")
        self.tree.heading("description", text="Descripción")

        self.tree.column(
            "date",
            width=150,
            anchor="center",
        )

        self.tree.column(
            "account",
            width=180,
            anchor="w",
        )

        self.tree.column(
            "category",
            width=150,
            anchor="w",
        )

        self.tree.column(
            "type",
            width=90,
            anchor="center",
        )

        self.tree.column(
            "amount",
            width=120,
            anchor="e",
        )

        self.tree.column(
            "description",
            width=350,
            anchor="w",
        )

        scrollbar = ttk.Scrollbar(
            self,
            orient="vertical",
            command=self.tree.yview,
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.tree.pack(
            side="left",
            fill="both",
            expand=True,
        )

        scrollbar.pack(
            side="right",
            fill="y",
        )


    def load_transactions(self) -> None:

        for item in self.tree.get_children():
            self.tree.delete(item)

        transactions = self.transaction_repository.get_all()

        for transaction in transactions:

            if transaction.account.parent_id is None:
                account_name = transaction.account.name
            else:
                parent = (
                    self.transaction_repository
                    .account_repository
                    .get_by_id(transaction.account.parent_id)
                )

                if parent is None:
                    account_name = transaction.account.name
                else:
                    account_name = (
                        f"{parent.name} / "
                        f"{transaction.account.name}"
                    )

            amount = f"{transaction.amount:,.2f}"

            self.tree.insert(
                "",
                "end",
                iid=str(transaction.id),
                values=(
                    transaction.date.strftime("%d/%m/%Y %H:%M"),
                    account_name,
                    transaction.category.name,
                    transaction.transaction_type.value,
                    amount,
                    transaction.description,
                ),
            )


    def get_selected_transaction_id(self) -> int | None:
        """Retorna el ID de la transacción seleccionada."""

        selected = self.tree.selection()

        if not selected:
            return None

        return int(selected[0])

    
    def set_selection_callback(self, callback) -> None:
        """Registra una función que será llamada cuando cambie la selección."""
        self.selection_callback = callback


    def _on_selection_changed(self, event=None) -> None:

        if self.selection_callback is not None:
            self.selection_callback()