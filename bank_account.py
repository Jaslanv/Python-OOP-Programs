
class BankAccount:

    # Constructor
    def __init__(self, name, account_number, balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    # Display account details
    def display(self):
        print("\n----- Account Details -----")
        print("Account Holder:", self.name)
        print("Account Number:", self.account_number)
        print("Balance:", self.balance)

    # Deposit money
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Amount deposited successfully!")
        else:
            print("Invalid deposit amount")

    # Withdraw money
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print("Amount withdrawn successfully!")
        else:
            print("Insufficient balance or invalid amount")


# Creating an object
account1 = BankAccount("Aman", 123456, 5000)

# Calling methods
account1.display()

account1.deposit(2000)
account1.withdraw(1000)

# Display updated balance
account1.display()
