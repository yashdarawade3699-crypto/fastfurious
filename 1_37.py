# Assumed category cutoffs: (50000, 10000); not specified in question.
class User:
    def __init__(self, name, wallet_id, balance):
        self.name = name
        self.wallet_id = wallet_id
        self.balance = balance

    def category(self):
        return 'Gold' if self.balance >= 50000 else 'Silver' if self.balance >= 10000 else 'Bronze'

    def __str__(self):
        return f"{self.name} | {self.wallet_id} | {self.balance} | {self.category()}"

    def display(self):
        print(self)

class Wallet:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        wallet_id = input("Wallet Id: ")
        balance = float(input("Balance: "))
        self.records.append(User(name, wallet_id, balance))

    def display(self):
        for record in self.records:
            record.display()

obj = Wallet()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
