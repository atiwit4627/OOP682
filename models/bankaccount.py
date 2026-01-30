class BankAccount:
    def __init__(self, balance):
        self.balance = balance
    
    def __add__(self, other):
        new_balance = self.balance + other.balance
        new_account = BankAccount(new_balance)
        return new_account
    
    def __str__(self):
        return f"BankAccount Balance: {self.balance:.2f}"