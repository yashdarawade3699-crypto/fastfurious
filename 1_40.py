class Order:
    def __init__(self, name, food_item, amount, category):
        self.name = name
        self.food_item = food_item
        self.amount = amount
        self.category = category

    def __str__(self):
        return f"{self.name} | {self.food_item} | {self.amount} | {self.category}"

    def display(self):
        print(self)

class Restaurant:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        food_item = input("Food Item: ")
        amount = float(input("Amount: "))
        category = input("Veg/Non-Veg: ")
        self.records.append(Order(name, food_item, amount, category))

    def display(self):
        for record in self.records:
            record.display()

obj = Restaurant()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
