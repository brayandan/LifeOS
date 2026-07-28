from core.database import Database
from finance.models.category import Category
from finance.models.transaction_type import TransactionType
from finance.repositories.category_repository import CategoryRepository


def print_title(title: str) -> None:
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def print_categories(repository: CategoryRepository) -> None:
    categories = repository.get_all()

    if not categories:
        print("No hay categorías registradas.")
        return

    for category in categories:
        print(category)
        print(f"Tipo: {category.transaction_type.value}")

        if category.description:
            print(f"Descripción: {category.description}")

        print("-" * 40)


def main() -> None:

    database = Database("data/lifeos.db")
    repository = CategoryRepository(database)

    repository.clear()

    # ==========================================================
    # CREATE
    # ==========================================================

    print_title("CREATE")

    category = Category(
        name="Comida",
        transaction_type=TransactionType.EXPENSE,
        description="Gastos en alimentación",
    )

    repository.save(category)

    print("✓ Categoría creada correctamente.\n")
    print(category)

    # ==========================================================
    # READ
    # ==========================================================

    print_title("READ BY ID")

    category_found = repository.get_by_id(category.id)

    if category_found:
        print("✓ Categoría encontrada.\n")
        print(category_found)
    else:
        print("✗ No se encontró la categoría.")

    # ==========================================================
    # UPDATE
    # ==========================================================

    print_title("UPDATE")

    category.rename("Restaurantes")
    category.description = "Restaurantes y comidas"

    repository.update(category)

    updated_category = repository.get_by_id(category.id)

    if updated_category:
        print("✓ Categoría actualizada.\n")
        print(updated_category)
    else:
        print("✗ Error al actualizar la categoría.")

    # ==========================================================
    # GET BY TRANSACTION TYPE
    # ==========================================================

    print_title("GET BY TRANSACTION TYPE")

    expense_categories = repository.get_by_transaction_type(
        TransactionType.EXPENSE
    )

    for cat in expense_categories:
        print(cat)

    # ==========================================================
    # LIST
    # ==========================================================

    print_title("LIST ALL")

    print_categories(repository)

    # ==========================================================
    # DELETE
    # ==========================================================

    print_title("DELETE")

    repository.delete(category.id)

    deleted_category = repository.get_by_id(category.id)

    if deleted_category is None:
        print(
            f"✓ Categoría con ID {category.id} eliminada correctamente."
        )
    else:
        print("✗ Error: la categoría sigue existiendo.")

    # ==========================================================
    # LIST AGAIN
    # ==========================================================

    print_title("LIST AFTER DELETE")

    print_categories(repository)


if __name__ == "__main__":
    main()