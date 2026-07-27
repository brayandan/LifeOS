from dataclasses import dataclass


@dataclass(slots=True)
class Category:
    """
    Representa una categoría para clasificar transacciones.
    """

    name: str
    description: str = ""

    def rename(self, new_name: str) -> None:
        new_name = new_name.strip()

        if not new_name:
            raise ValueError("Category name cannot be empty.")

        self.name = new_name

    def __str__(self) -> str:
        return self.name