class Account:
    def __init__(self, account_number: str, account_holder: str, account_balance: float = 0.0):
        self.account_number = account_number
        self.account_holder = account_holder
        self.account_balance = account_balance

    def deposit(self, amount: float):
        """Add amount to account balance."""
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.account_balance = amount
        print(f"Deposited ${amount:.2f}. New balance: ${self.account_balance:.2f}")

   