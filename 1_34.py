# Assumed category cutoffs: (1000, 500); not specified in question.
class Bike:
    def __init__(self, bike_no, model, rent):
        self.bike_no = bike_no
        self.model = model
        self.rent = rent

    def category(self):
        return 'Premium' if self.rent >= 1000 else 'Standard' if self.rent >= 500 else 'Economy'

    def __str__(self):
        return f"{self.bike_no} | {self.model} | {self.rent} | {self.category()}"

    def display(self):
        print(self)

class RentalAgency:
    def __init__(self):
        self.records = []

    def add(self):
        bike_no = input("Bike No: ")
        model = input("Model: ")
        rent = float(input("Rent: "))
        self.records.append(Bike(bike_no, model, rent))

    def display(self):
        for record in self.records:
            record.display()

obj = RentalAgency()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
