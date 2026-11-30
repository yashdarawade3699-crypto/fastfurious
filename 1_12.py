# Assumed category cutoffs: (1500, 800); not specified in question.
class Passenger:
    def __init__(self, name, ticket_no, fare):
        self.name = name
        self.ticket_no = ticket_no
        self.fare = fare

    def category(self):
        return 'Premium' if self.fare >= 1500 else 'Standard' if self.fare >= 800 else 'Economy'

    def __str__(self):
        return f"{self.name} | {self.ticket_no} | {self.fare} | {self.category()}"

    def display(self):
        print(self)

class Bus:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        ticket_no = input("Ticket No: ")
        fare = float(input("Fare: "))
        self.records.append(Passenger(name, ticket_no, fare))

    def display(self):
        for record in self.records:
            record.display()

obj = Bus()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
