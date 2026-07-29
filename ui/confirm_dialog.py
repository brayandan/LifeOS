import customtkinter as ctk


class ConfirmDialog(ctk.CTkToplevel):

    def __init__(
        self,
        parent,
        title: str,
        text: str,
        confirm_text: str = "Aceptar",
    ) -> None:
        super().__init__(parent)

        self.result = False

        self.title(title)
        self.geometry("420x180")
        self.resizable(False, False)

        self.transient(parent)
        self.grab_set()
        self.protocol(
            "WM_DELETE_WINDOW",
            self.cancel,
        )

        self.create_widgets(
            text=text,
            confirm_text=confirm_text,
        )

    def create_widgets(
        self,
        text: str,
        confirm_text: str,
    ) -> None:

        label = ctk.CTkLabel(
            self,
            text=text,
            wraplength=340,
            justify="center",
            font=("Segoe UI", 14),
        )

        label.pack(
            padx=20,
            pady=(25, 20),
        )

        buttons_frame = ctk.CTkFrame(
            self,
            fg_color="transparent",
        )

        buttons_frame.pack(
            fill="x",
            padx=20,
            pady=(0, 20),
        )

        cancel_button = ctk.CTkButton(
            buttons_frame,
            text="Cancelar",
            command=self.cancel,
        )

        cancel_button.pack(
            side="left",
            expand=True,
            padx=(0, 10),
        )

        confirm_button = ctk.CTkButton(
            buttons_frame,
            text=confirm_text,
            fg_color="#C0392B",
            hover_color="#A93226",
            command=self.confirm,
        )

        confirm_button.pack(
            side="right",
            expand=True,
        )

    def confirm(self) -> None:

        self.result = True
        self.destroy()

    def cancel(self) -> None:

        self.result = False
        self.destroy()

    def show(self) -> bool:

        self.wait_window()

        return self.result