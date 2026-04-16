from datetime import datetime

class Transaction:
    def __init__(self, txn_id, acc_no, txn_type, amount, remarks=""):
        self.txn_id = txn_id
        self.account_number = acc_no
        self.txn_type = txn_type
        self.amount = amount
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.remarks = remarks

    def to_dict(self):
        return {
            "Txn ID": self.txn_id,
            "Account No": self.account_number,
            "Type": self.txn_type,
            "Amount": self.amount,
            "Time": self.timestamp,
            "Remarks": self.remarks
        }