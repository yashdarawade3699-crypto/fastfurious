class Recharge:
    def __init__(self, name, mobile_no, amount, category):
        self.name = name
        self.mobile_no = mobile_no
        self.amount = amount
        self.category = category

    def __str__(self):
        return f"{self.name} | {self.mobile_no} | {self.amount} | {self.category}"

    def display(self):
        print(self)

class ServiceProvider:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        mobile_no = input("Mobile No: ")
        amount = float(input("Amount: "))
        category = input("Daily/Monthly/Annual: ")
        self.records.append(Recharge(name, mobile_no, amount, category))

    def display(self):
        for record in self.records:
            record.display()

obj = ServiceProvider()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
