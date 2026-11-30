class Customer:
    def __init__(self, name, fuel_type, amount):
        self.name = name
        self.fuel_type = fuel_type
        self.amount = amount

    def __str__(self):
        return f"{self.name} | {self.fuel_type} | {self.amount}"

    def display(self):
        print(self)

class PetrolPump:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        fuel_type = input("Fuel Type: ")
        amount = float(input("Amount: "))
        self.records.append(Customer(name, fuel_type, amount))

    def display(self):
        for record in self.records:
            record.display()

obj = PetrolPump()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
