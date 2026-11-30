class Vehicle:
    def __init__(self, vehicle_no, vehicle_type, rent):
        self.vehicle_no = vehicle_no
        self.vehicle_type = vehicle_type
        self.rent = rent

    def __str__(self):
        return f"{self.vehicle_no} | {self.vehicle_type} | {self.rent}"

    def display(self):
        print(self)

class RentalAgency:
    def __init__(self):
        self.records = []

    def add(self):
        vehicle_no = input("Vehicle No: ")
        vehicle_type = input("Vehicle Type: ")
        rent = float(input("Rent: "))
        self.records.append(Vehicle(vehicle_no, vehicle_type, rent))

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
