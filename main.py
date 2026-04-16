from models import Account, Transaction
from services import BankingService
from utils import *

# Initialize service
bank = BankingService()
bank.accounts = load_accounts()

# ---------------- AUTH SYSTEM ----------------
print("=== WELCOME TO SMART BANKING SYSTEM ===")
print("1. Register")
print("2. Login")

choice = input("Enter choice: ")

if choice == "1":
    register()

if not login():
    print("Exiting...")
    exit()

# ---------------- MAIN MENU ----------------
while True:
    print("\n=== SMART BANKING SYSTEM ===")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. View Accounts")
    print("6. View Transactions")
    print("7. Analytics")
    print("8. Save Data")
    print("9. Charts")
    print("0. Exit")

    choice = input("Enter choice: ")

    try:
        # CREATE ACCOUNT
        if choice == "1":
            acc_no = int(input("Account No: "))
            name = input("Name: ")
            acc_type = input("Type (Savings/Current): ")
            balance = float(input("Initial Balance: "))

            validate_amount(balance)

            bank.create_account(acc_no, name, acc_type, balance)
            print("✅ Account created!")

        # DEPOSIT
        elif choice == "2":
            acc_no = int(input("Account No: "))
            amount = float(input("Amount: "))

            validate_amount(amount)

            bank.deposit(acc_no, amount)
            bank.transactions.append(Transaction(len(bank.transactions)+1, acc_no, "Deposit", amount))
            print("✅ Deposit successful!")

        # WITHDRAW
        elif choice == "3":
            acc_no = int(input("Account No: "))
            amount = float(input("Amount: "))

            validate_amount(amount)

            bank.withdraw(acc_no, amount)
            bank.transactions.append(Transaction(len(bank.transactions)+1, acc_no, "Withdraw", amount))
            print("✅ Withdrawal successful!")

        # TRANSFER
        elif choice == "4":
            from_acc = int(input("From Account: "))
            to_acc = int(input("To Account: "))
            amount = float(input("Amount: "))

            validate_amount(amount)

            bank.transfer(from_acc, to_acc, amount)
            bank.transactions.append(Transaction(len(bank.transactions)+1, from_acc, "Transfer", amount))
            print("✅ Transfer successful!")

        # VIEW ACCOUNTS
        elif choice == "5":
            for acc in bank.accounts.values():
                print(vars(acc))

        # VIEW TRANSACTIONS
        elif choice == "6":
            for txn in bank.transactions:
                print(vars(txn))

        # ANALYTICS
        elif choice == "7":
            balances = [acc.balance for acc in bank.accounts.values()]
            print("Total Balance:", total_balance(balances))
            print("Average Balance:", avg_balance(balances))
            print("Max Balance:", max_balance(balances))
            print("Min Balance:", min_balance(balances))

        # SAVE DATA
        elif choice == "8":
            save_accounts(bank.accounts)
            save_transactions(bank.transactions)
            print("💾 Data saved!")

        # CHARTS
        elif choice == "9":
            names = [acc.holder_name for acc in bank.accounts.values()]
            balances = [acc.balance for acc in bank.accounts.values()]
            show_chart(names, balances)

        # EXIT
        elif choice == "0":
            print("👋 Exiting system...")
            break

        else:
            print("❌ Invalid choice")

    except Exception as e:
        print("⚠ Error:", e)