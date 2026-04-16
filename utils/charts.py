import matplotlib.pyplot as plt

def show_chart(names, balances):
    plt.bar(names, balances)
    plt.xlabel("Account Holder")
    plt.ylabel("Balance")
    plt.title("Account Balances")
    plt.show()