class Equipment:
    def __init__(self, name, quantity, price, category):
        self.name = name
        self.quantity = quantity
        self.price = price
        self.category = category

    def __str__(self):
        return f"{self.name} | {self.quantity} | {self.price} | {self.category}"

    def display(self):
        print(self)

class Store:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        quantity = float(input("Quantity: "))
        price = float(input("Price: "))
        category = input("Indoor/Outdoor: ")
        self.records.append(Equipment(name, quantity, price, category))

    def display(self):
        for record in self.records:
            record.display()

obj = Store()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
