# Assumed category cutoffs: (20000,); not specified in question.
class Passenger:
    def __init__(self, name, flight_no, fare):
        self.name = name
        self.flight_no = flight_no
        self.fare = fare

    def category(self):
        return 'Business Class' if self.fare >= 20000 else 'Economy Class'

    def __str__(self):
        return f"{self.name} | {self.flight_no} | {self.fare} | {self.category()}"

    def display(self):
        print(self)

class Airline:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        flight_no = input("Flight No: ")
        fare = float(input("Fare: "))
        self.records.append(Passenger(name, flight_no, fare))

    def display(self):
        for record in self.records:
            record.display()

obj = Airline()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
