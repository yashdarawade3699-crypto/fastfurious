class Coffee:
    def __init__(self, name, size, price):
        self.name = name
        self.size = size
        self.price = price

    def __str__(self):
        return f"{self.name} | {self.size} | {self.price}"

    def display(self):
        print(self)

class Cafe:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        size = input("Size: ")
        price = float(input("Price: "))
        self.records.append(Coffee(name, size, price))

    def display(self):
        for record in self.records:
            record.display()

obj = Cafe()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
