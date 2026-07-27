from enum import Enum


class AccountType(Enum):
    BANK = "Bank"
    CASH = "Cash"
    CREDIT_CARD = "Credit Card"
    SAVINGS = "Savings"
    INVESTMENT = "Investment"