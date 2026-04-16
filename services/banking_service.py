from models.account import Account
from models.transaction import Transaction

class BankingService:
    def __init__(self):
        self.accounts = {}
        self.transactions = []
        self.txn_counter = 1

    def create_account(self, acc_no, name, acc_type, balance):
        if acc_no in self.accounts:
            raise Exception("Account already exists")

        account = Account(acc_no, name, acc_type, balance)
        self.accounts[acc_no] = account
        return account

    def get_account(self, acc_no):
        return self.accounts.get(acc_no)

    def deposit(self, acc_no, amount):
        acc = self.get_account(acc_no)
        if not acc:
            raise Exception("Account not found")

        acc.deposit(amount)
        self._add_transaction(acc_no, "Deposit", amount)

    def withdraw(self, acc_no, amount):
        acc = self.get_account(acc_no)
        if not acc:
            raise Exception("Account not found")

        acc.withdraw(amount)
        self._add_transaction(acc_no, "Withdraw", amount)

    def transfer(self, from_acc, to_acc, amount):
        acc1 = self.get_account(from_acc)
        acc2 = self.get_account(to_acc)

        if not acc1 or not acc2:
            raise Exception("Invalid accounts")

        acc1.transfer(acc2, amount)
        self._add_transaction(from_acc, "Transfer", amount, f"To {to_acc}")

    def _add_transaction(self, acc_no, txn_type, amount, remarks=""):
        txn = Transaction(self.txn_counter, acc_no, txn_type, amount, remarks)
        self.transactions.append(txn)
        self.txn_counter += 1

    def view_all_accounts(self):
        for acc in self.accounts.values():
            acc.display()

    def view_transactions(self):
        for txn in self.transactions:
            print(txn.to_dict())