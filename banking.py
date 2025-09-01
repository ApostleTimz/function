"""
Bank Account Simulation

Task:
- Manage simple bank accounts.
- Store accounts in dictionary { "account_number": {"name": str, "balance": float} }
- Deposit, withdraw, transfer between accounts.
- Use *args for batch deposits/withdrawals.
- Use **kwargs for flexible account creation (e.g., overdraft_limit).

// NOT FOR THIS TASK
Future OOP Extension:
- BankAccount class with methods deposit(), withdraw(), transfer().
- Bank class to manage all accounts.
"""
"""
accounts = {}

def create_account(account_number, name, **kwargs):
    Create an account with optional features like overdraft_limit.
    pass

def deposit(account_number, amount):
    Deposit money into account.
        return "Account not found!" (if account does not exists)
        return Deposited {amount} into {accounts name}'s account. if account exists
    """

#def withdraw(account_number, amount):
    #Withdraw money if balance is sufficient. else: insufficient funds

#def transfer(from_acc, to_acc, amount):
    #ransfer money between accounts. if funds is sufficient"""

accounts = {}

def create_account(account_number, name, **kwargs):
    accounts[account_number] = {"name": name, "balance": 0.0, **kwargs}

def deposit(account_number, amount):
    if account_number in accounts:
        accounts[account_number]["balance"] += amount
        return f"Deposited {amount} into {accounts[account_number]['name']}'s account."
    return "Account not found!"

def withdraw(account_number, amount):
    if account_number in accounts:
        if accounts[account_number]["balance"] + accounts[account_number].get("overdraft_limit", 0) >= amount:
            accounts[account_number]["balance"] -= amount
            return f"Withdrew {amount} from {accounts[account_number]['name']}'s account."
        return "Insufficient funds"
    return "Account not found!"

def transfer(from_acc, to_acc, amount):
    if from_acc in accounts and to_acc in accounts:
        if accounts[from_acc]["balance"] + accounts[from_acc].get("overdraft_limit", 0) >= amount:
            accounts[from_acc]["balance"] -= amount
            accounts[to_acc]["balance"] += amount
            return f"Transferred {amount} from {accounts[from_acc]['name']} to {accounts[to_acc]['name']}."
        return "Insufficient funds"
    return "Account not found!"

