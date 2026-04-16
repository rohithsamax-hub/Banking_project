import csv
import os

def save_accounts(accounts):
    os.makedirs("data", exist_ok=True)

    file = "data/accounts.csv"
    file_exists = os.path.isfile(file)

    with open(file, "w", newline="") as f:
        writer = csv.writer(f)

        # Write header
        writer.writerow(["Account No", "Name", "Type", "Balance", "Status"])

        # Write data
        for acc in accounts.values():
            writer.writerow([
                acc.account_number,
                acc.holder_name,
                acc.account_type,
                acc.balance,
                acc.status
            ])

    print("✅ Accounts saved correctly!")
def save_transactions(transactions):
    os.makedirs("data", exist_ok=True)

    with open("data/transactions.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Txn ID", "Account No", "Type", "Amount"])

        for txn in transactions:
            writer.writerow([
                txn.txn_id,
                txn.account_number,
                txn.txn_type,
                txn.amount
            ])
def load_accounts():
    import csv
    accounts = {}

    try:
        with open("data/accounts.csv", "r") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    from models import Account
                    acc = Account(
                        int(row["Account No"]),
                        row["Name"],
                        row["Type"],
                        float(row["Balance"])
                    )
                    accounts[acc.account_number] = acc
                except:
                    continue   # skip wrong rows
    except:
        pass

    return accounts