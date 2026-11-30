# Assumed category cutoffs: (3000, 1000); not specified in question.
class Cloth:
    def __init__(self, brand, size, price):
        self.brand = brand
        self.size = size
        self.price = price

    def category(self):
        return 'Premium' if self.price >= 3000 else 'Standard' if self.price >= 1000 else 'Budget'

    def __str__(self):
        return f"{self.brand} | {self.size} | {self.price} | {self.category()}"

    def display(self):
        print(self)

class Store:
    def __init__(self):
        self.records = []

    def add(self):
        brand = input("Brand: ")
        size = input("Size: ")
        price = float(input("Price: "))
        self.records.append(Cloth(brand, size, price))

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
