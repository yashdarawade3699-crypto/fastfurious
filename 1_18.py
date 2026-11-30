class BakeryItem:
    def __init__(self, name, category, price):
        self.name = name
        self.category = category
        self.price = price

    def __str__(self):
        return f"{self.name} | {self.category} | {self.price}"

    def display(self):
        print(self)

class Bakery:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        category = input(": ")
        price = float(input("Price: "))
        self.records.append(BakeryItem(name, category, price))

    def display(self):
        for record in self.records:
            record.display()

obj = Bakery()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
