class Fruit:
    def __init__(self, name, quantity, price):
        self.name = name
        self.quantity = quantity
        self.price = price

    def __str__(self):
        return f"{self.name} | {self.quantity} | {self.price}"

    def display(self):
        print(self)

class FruitShop:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        quantity = float(input("Quantity: "))
        price = float(input("Price: "))
        self.records.append(Fruit(name, quantity, price))

    def display(self):
        for record in self.records:
            record.display()

obj = FruitShop()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
