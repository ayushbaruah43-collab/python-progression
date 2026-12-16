"""Level 2: classes, encapsulation, dunder methods."""


class BankAccount:
    interest_rate = 0.02  # class attribute

    def __init__(self, owner: str, balance: float = 0):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self) -> float:
        return self._balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount

    @classmethod
    def from_string(cls, s: str) -> "BankAccount":
        owner, balance = s.split(":")
        return cls(owner, float(balance))

    @staticmethod
    def is_valid_amount(x) -> bool:
        return isinstance(x, (int, float)) and x > 0

    def __repr__(self) -> str:
        return f"BankAccount({self.owner!r}, {self._balance:.2f})"

    def __eq__(self, other) -> bool:
        return isinstance(other, BankAccount) and (self.owner, self._balance) == (other.owner, other._balance)

    def __add__(self, other: "BankAccount") -> "BankAccount":
        return BankAccount(f"{self.owner}&{other.owner}", self._balance + other._balance)


if __name__ == "__main__":
    acct = BankAccount.from_string("Maya:100")
    acct.deposit(50)
    acct.withdraw(30)
    print(acct, acct.balance)
    print(acct + BankAccount("Raj", 10))
