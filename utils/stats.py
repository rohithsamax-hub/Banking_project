def total_balance(balances):
    return sum(balances)

def avg_balance(balances):
    return sum(balances) / len(balances) if balances else 0

def max_balance(balances):
    return max(balances) if balances else 0

def min_balance(balances):
    return min(balances) if balances else 0