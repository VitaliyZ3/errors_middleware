class InsufficientFundsError(Exception):
    error_code: str = "INSUFFICIENT_FUNDS"

    def __init__(self, balance: float, amount: float):
        self.balance = balance
        self.amount = amount

    def __str__(self):
        return f"Недостатньо коштів. Баланс: {self.balance}, Зроблено запит на: {self.amount}"


class AmountCantBeZeroError(Exception):
    error_code: str = "AMOUNT_CANT_BE_ZERO"

    def __str__(self):
        return "Amount can`t be zero"