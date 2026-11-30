# Assumed category cutoffs: (5000, 1000); not specified in question.
class Mobile:
    def __init__(self, brand, model, cost):
        self.brand = brand
        self.model = model
        self.cost = cost

    def category(self):
        return 'Minor' if self.cost >= 5000 else 'Moderate' if self.cost >= 1000 else 'Major'

    def __str__(self):
        return f"{self.brand} | {self.model} | {self.cost} | {self.category()}"

    def display(self):
        print(self)

class ServiceCenter:
    def __init__(self):
        self.records = []

    def add(self):
        brand = input("Brand: ")
        model = input("Model: ")
        cost = float(input("Cost: "))
        self.records.append(Mobile(brand, model, cost))

    def display(self):
        for record in self.records:
            record.display()

obj = ServiceCenter()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
