import customtkinter as ctk

from finance.repositories.account_repository import AccountRepository
from finance.repositories.category_repository import CategoryRepository
from finance.repositories.transaction_repository import TransactionRepository

from ui.transaction_dialog import TransactionDialog
from ui.transaction_table import TransactionTable

from ui.styles import configure_treeview_style
from ui.confirm_dialog import ConfirmDialog

class MainWindow(ctk.CTk):

    def __init__(
        self,
        account_repository: AccountRepository,
        category_repository: CategoryRepository,
        transaction_repository: TransactionRepository,
    ) -> None:
        super().__init__()

        self.account_repository = account_repository
        self.category_repository = category_repository
        self.transaction_repository = transaction_repository

        self.title("LifeOS")
        self.geometry("1200x700")

        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        configure_treeview_style()

        self.create_widgets()

    def create_widgets(self) -> None:

        title = ctk.CTkLabel(
            self,
            text="LifeOS",
            font=("Segoe UI", 30, "bold"),
        )
        title.pack(pady=(20, 5))

        subtitle = ctk.CTkLabel(
            self,
            text="Organiza tu vida, una decisión a la vez.",
            font=("Segoe UI", 16),
        )
        subtitle.pack(pady=(0, 30))

        self.transaction_button = ctk.CTkButton(
            self,
            text="Registrar transacción",
            width=250,
            height=45,
            command=self.open_transaction_dialog,
        )
        self.transaction_button.pack()

        self.history_frame = ctk.CTkFrame(self)

        self.history_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20,
        )

        history_label = ctk.CTkLabel(
            self.history_frame,
            text="Historial",
            font=("Segoe UI", 22, "bold"),
        )
        history_label.pack(pady=(20, 10))

        self.table_frame = ctk.CTkFrame(
            self.history_frame,
            fg_color="transparent",
        )

        self.table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 10),
        )

        self.transaction_table = TransactionTable(
            self.table_frame,
            self.transaction_repository,
        )

        self.transaction_table.pack(
            fill="both",
            expand=True,
        )

        self.transaction_table.set_selection_callback(
            self.on_transaction_selected
        )

        # --------------------------------------------------
        # Barra de acciones
        # --------------------------------------------------

        self.actions_frame = ctk.CTkFrame(
            self.history_frame,
            fg_color="transparent",
        )

        self.actions_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 20),
        )

        self.edit_button = ctk.CTkButton(
            self.actions_frame,
            text="Editar",
            width=120,
            state="disabled",
            command=self.edit_transaction,
        )

        self.edit_button.pack(
            side="left",
        )

        self.delete_button = ctk.CTkButton(
            self.actions_frame,
            text="Eliminar",
            width=120,
            fg_color="#C0392B",
            hover_color="#A93226",
            state="disabled",
            command=self.delete_transaction,
        )

        self.delete_button.pack(
            side="right",
        )

    def refresh_transactions(self) -> None:

        self.transaction_table.load_transactions()

        self.edit_button.configure(state="disabled")
        self.delete_button.configure(state="disabled")

    def open_transaction_dialog(self) -> None:

        dialog = TransactionDialog(
            parent=self,
            account_repository=self.account_repository,
            category_repository=self.category_repository,
            transaction_repository=self.transaction_repository,
        )

        self.wait_window(dialog)

        self.refresh_transactions()

    def on_transaction_selected(self) -> None:

        selected = self.transaction_table.get_selected_transaction_id()

        state = "normal" if selected is not None else "disabled"

        self.edit_button.configure(state=state)
        self.delete_button.configure(state=state)


    def edit_transaction(self) -> None:

        transaction_id = (
            self.transaction_table.get_selected_transaction_id()
        )

        if transaction_id is None:
            return

        transaction = (
            self.transaction_repository.get_by_id(
                transaction_id
            )
        )

        if transaction is None:
            return

        dialog = TransactionDialog(
            parent=self,
            account_repository=self.account_repository,
            category_repository=self.category_repository,
            transaction_repository=self.transaction_repository,
            transaction=transaction,
        )

        self.wait_window(dialog)

        self.refresh_transactions()


    def delete_transaction(self) -> None:

        transaction_id = (
            self.transaction_table.get_selected_transaction_id()
        )

        if transaction_id is None:
            return

        confirmed = ConfirmDialog(
            parent=self,
            title="Eliminar transacción",
            text=(
                "¿Deseas eliminar la transacción "
                "seleccionada?"
            ),
            confirm_text="Eliminar",
        ).show()

        if not confirmed:
            return

        self.transaction_repository.delete(transaction_id)

        self.refresh_transactions()