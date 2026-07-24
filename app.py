"""
LifeOS

Punto de entrada de la aplicación.
"""

from datetime import datetime


def main() -> None:
    print("=" * 50)
    print("🚀 LifeOS")
    print("=" * 50)
    print(f"Iniciado correctamente: {datetime.now()}")
    print("=" * 50)


if __name__ == "__main__":
    main()