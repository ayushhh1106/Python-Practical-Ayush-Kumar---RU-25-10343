# Name: <Ayush kumar> | Roll No: <RU-25-10343> | Unit: 3 | Question: 3.1
class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, acc_no, owner, balance=0.0):
        if not BankAccount.validate_acc_no(acc_no):
            raise ValueError("Account number must be 8 digits")
        if balance < 0:
            raise ValueError("Opening balance cannot be negative")
        self._acc_no = acc_no          # protected
        self.owner = owner
        self.__balance = balance       # private
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_acc_no(n):
        return n.isdigit() and len(n) == 8

    @classmethod
    def set_interest_rate(cls, rate):
        cls.interest_rate = rate

    @property
    def acc_no(self):
        return self._acc_no

    def get_balance(self):
        return self.__balance

    def deposit(self, amt):
        if amt <= 0:
            raise ValueError("Deposit must be positive")
        self.__balance += amt
        self.history.append(f"Deposit +{amt}")

    def withdraw(self, amt):
        if amt <= 0:
            raise ValueError("Withdrawal must be positive")
        if amt > self.__balance:  # overdraft protection
            raise ValueError("Insufficient funds (overdraft blocked)")
        self.__balance -= amt
        self.history.append(f"Withdraw -{amt}")

    def transfer(self, other, amt):
        self.withdraw(amt)
        other.deposit(amt)
        self.history.append(f"Transfer to {other.acc_no}: -{amt}")
        other.history.append(f"Transfer from {self.acc_no}: +{amt}")

accounts = {}

def get(prompt="Account no: "):
    n = input(prompt)
    if n not in accounts:
        raise KeyError("Account not found")
    return accounts[n]

while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Balance+History 6.Set interest rate 0.Exit")
    ch = input("Choice: ")
    try:
        if ch == "1":
            no = input("New 8-digit account no: ")
            if no in accounts:
                raise ValueError("Account already exists")
            accounts[no] = BankAccount(no, input("Owner: "), float(input("Opening balance: ")))
            print("Created. Total accounts:", BankAccount.total_accounts)
        elif ch == "2":
            get().deposit(float(input("Amount: ")))
        elif ch == "3":
            get().withdraw(float(input("Amount: ")))
        elif ch == "4":
            src = get("From account: ")
            dst = get("To account: ")
            src.transfer(dst, float(input("Amount: ")))
        elif ch == "5":
            acc = get()
            print("Balance:", acc.get_balance(), "| History:", acc.history)
        elif ch == "6":
            BankAccount.set_interest_rate(float(input("New rate %: ")))
            print("Rate now", BankAccount.interest_rate)
        elif ch == "0":
            break
        else:
            print("Invalid choice")
    except (ValueError, KeyError) as e:
        print("Error:", e)
