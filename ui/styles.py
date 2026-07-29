from tkinter import ttk


def configure_treeview_style() -> None:

    style = ttk.Style()

    style.theme_use("clam")

    # -----------------------------
    # Treeview
    # -----------------------------

    style.configure(
        "Treeview",
        background="#2B2B2B",
        foreground="white",
        fieldbackground="#2B2B2B",
        rowheight=30,
        borderwidth=0,
        font=("Segoe UI", 11),
    )

    style.map(
        "Treeview",
        background=[
            ("selected", "#1F6AA5"),
        ],
        foreground=[
            ("selected", "white"),
        ],
    )

    # -----------------------------
    # Encabezados
    # -----------------------------

    style.configure(
        "Treeview.Heading",
        background="#3A3A3A",
        foreground="white",
        relief="flat",
        font=("Segoe UI", 11, "bold"),
    )

    style.map(
        "Treeview.Heading",
        background=[
            ("active", "#4A4A4A"),
        ]
    )