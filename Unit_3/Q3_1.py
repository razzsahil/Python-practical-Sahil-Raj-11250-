# Name: Sahil Raj
# Roll Number: 11250
# Unit: 3
# Question Number: 3.1

class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, owner, opening_balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6 to 12 digits.")
        self._account_number = account_number  # protected
        self.owner = owner
        self.__balance = float(opening_balance)  # private
        self.transaction_history = [("Opening balance", self.__balance)]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(number):
        return str(number).isdigit() and 6 <= len(str(number)) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = new_rate

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.transaction_history.append(("Deposit", amount))
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:
            raise ValueError("Overdraft protection: insufficient balance.")
        self.__balance -= amount
        self.transaction_history.append(("Withdrawal", amount))
        return self.__balance

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.transaction_history.append((f"Transfer to {other.owner}", amount))
        other.transaction_history.append((f"Transfer from {self.owner}", amount))

    def get_balance(self):
        return self.__balance

    def display(self):
        print(f"{self.owner} | A/C {self._account_number} | Balance: Rs.{self.__balance:.2f}")

def main():
    account1 = BankAccount("123456", "Sahil", 5000)
    account2 = BankAccount("654321", "Aarav", 2500)
    account1.deposit(1000)
    account1.withdraw(500)
    account1.transfer(account2, 750)
    BankAccount.update_interest_rate(0.05)

    print("--- BANK ACCOUNTS ---")
    account1.display()
    account2.display()
    print("Total accounts:", BankAccount.total_accounts)
    print("Updated interest rate:", BankAccount.interest_rate * 100, "%")
    print("Sahil transaction history:", account1.transaction_history)
    print("Aarav transaction history:", account2.transaction_history)

if __name__ == "__main__":
    main()
