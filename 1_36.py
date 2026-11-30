# Assumed category cutoffs: (10, 5); not specified in question.
class Parcel:
    def __init__(self, parcel_id, sender, weight):
        self.parcel_id = parcel_id
        self.sender = sender
        self.weight = weight

    def category(self):
        return 'Light' if self.weight >= 10 else 'Medium' if self.weight >= 5 else 'Heavy'

    def __str__(self):
        return f"{self.parcel_id} | {self.sender} | {self.weight} | {self.category()}"

    def display(self):
        print(self)

class CourierService:
    def __init__(self):
        self.records = []

    def add(self):
        parcel_id = input("Parcel Id: ")
        sender = input("Sender: ")
        weight = float(input("Weight: "))
        self.records.append(Parcel(parcel_id, sender, weight))

    def display(self):
        for record in self.records:
            record.display()

obj = CourierService()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
