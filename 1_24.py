class Vehicle:
    def __init__(self, vehicle_no, owner, premium, category):
        self.vehicle_no = vehicle_no
        self.owner = owner
        self.premium = premium
        self.category = category

    def __str__(self):
        return f"{self.vehicle_no} | {self.owner} | {self.premium} | {self.category}"

    def display(self):
        print(self)

class InsuranceOffice:
    def __init__(self):
        self.records = []

    def add(self):
        vehicle_no = input("Vehicle No: ")
        owner = input("Owner: ")
        premium = float(input("Premium: "))
        category = input("Comprehensive/Third Party: ")
        self.records.append(Vehicle(vehicle_no, owner, premium, category))

    def display(self):
        for record in self.records:
            record.display()

obj = InsuranceOffice()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
