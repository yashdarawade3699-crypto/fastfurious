# Assumed category cutoffs: (50000, 20000); not specified in question.
class Mobile:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def category(self):
        return 'Premium' if self.price >= 50000 else 'Mid-range' if self.price >= 20000 else 'Budget'

    def __str__(self):
        return f"{self.brand} | {self.model} | {self.price} | {self.category()}"

    def display(self):
        print(self)

class Store:
    def __init__(self):
        self.records = []

    def add(self):
        brand = input("Brand: ")
        model = input("Model: ")
        price = float(input("Price: "))
        self.records.append(Mobile(brand, model, price))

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
