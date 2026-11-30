# Assumed category cutoffs: (10000, 5000); not specified in question.
class Bill:
    def __init__(self, name, bill_no, amount):
        self.name = name
        self.bill_no = bill_no
        self.amount = amount

    def category(self):
        return 'High Value' if self.amount >= 10000 else 'Medium Value' if self.amount >= 5000 else 'Low Value'

    def __str__(self):
        return f"{self.name} | {self.bill_no} | {self.amount} | {self.category()}"

    def display(self):
        print(self)

class Pharmacy:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        bill_no = input("Bill No: ")
        amount = float(input("Amount: "))
        self.records.append(Bill(name, bill_no, amount))

    def display(self):
        for record in self.records:
            record.display()

obj = Pharmacy()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
