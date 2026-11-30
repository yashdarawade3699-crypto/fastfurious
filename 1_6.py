class Toy:
    def __init__(self, name, age_group, price):
        self.name = name
        self.age_group = age_group
        self.price = price

    def __str__(self):
        return f"{self.name} | {self.age_group} | {self.price}"

    def display(self):
        print(self)

class Store:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        age_group = input("Age Group: ")
        price = float(input("Price: "))
        self.records.append(Toy(name, age_group, price))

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
