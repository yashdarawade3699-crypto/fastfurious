class Car:
    def __init__(self, car_no, model, rent, category):
        self.car_no = car_no
        self.model = model
        self.rent = rent
        self.category = category

    def __str__(self):
        return f"{self.car_no} | {self.model} | {self.rent} | {self.category}"

    def display(self):
        print(self)

class RentalAgency:
    def __init__(self):
        self.records = []

    def add(self):
        car_no = input("Car No: ")
        model = input("Model: ")
        rent = float(input("Rent: "))
        category = input("Luxury/Sedan/Hatchback: ")
        self.records.append(Car(car_no, model, rent, category))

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
