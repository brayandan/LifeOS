import customtkinter as ctk

from finance.repositories.account_repository import AccountRepository
from finance.repositories.category_repository import CategoryRepository
from finance.repositories.transaction_repository import TransactionRepository

from ui.transaction_dialog import TransactionDialog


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

        history_label.pack(pady=20)

    def open_transaction_dialog(self) -> None:

        TransactionDialog(
            parent=self,
            account_repository=self.account_repository,
            category_repository=self.category_repository,
            transaction_repository=self.transaction_repository,
        )