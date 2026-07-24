from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Account:
    """
    Representa una cuenta financiera del usuario.
    """

    name: str
    account_type: str
    currency: str = "COP"
    initial_balance: Decimal = Decimal("0.00")