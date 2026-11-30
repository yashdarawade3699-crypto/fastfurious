# Assumed category cutoffs: (2000, 1000); not specified in question.
class Passenger:
    def __init__(self, name, train_no, fare):
        self.name = name
        self.train_no = train_no
        self.fare = fare

    def category(self):
        return 'First Class' if self.fare >= 2000 else 'Second Class' if self.fare >= 1000 else 'Sleeper Class'

    def __str__(self):
        return f"{self.name} | {self.train_no} | {self.fare} | {self.category()}"

    def display(self):
        print(self)

class Railway:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        train_no = input("Train No: ")
        fare = float(input("Fare: "))
        self.records.append(Passenger(name, train_no, fare))

    def display(self):
        for record in self.records:
            record.display()

obj = Railway()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
