from dataclasses import dataclass

@dataclass
class Expense:
    amount: float
    category: str
    description: str
    def __post_init__(self):
        if self.amount <= 0:
            raise ValueError("Amount must be positive")

