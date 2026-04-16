from datetime import datetime

class Account:
    def __init__(self, acc_no, name, acc_type, balance):
        self.account_number = acc_no
        self.holder_name = name
        self.account_type = acc_type
        self.balance = balance
        self.created_on = datetime.now().strftime("%Y-%m-%d")
        self.status = "Active"

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            raise Exception("Insufficient Balance")
        self.balance -= amount

    def transfer(self, target_account, amount):
        self.withdraw(amount)
        target_account.deposit(amount)

    def to_dict(self):
        return {
            "Account No": self.account_number,
            "Name": self.holder_name,
            "Type": self.account_type,
            "Balance": self.balance,
            "Status": self.status,
            "Created": self.created_on
        }

    def display(self):
        print(self.to_dict())