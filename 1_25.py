# Assumed category cutoffs: (1000, 500); not specified in question.
class Player:
    def __init__(self, name, jersey_no, runs):
        self.name = name
        self.jersey_no = jersey_no
        self.runs = runs

    def category(self):
        return 'Excellent' if self.runs >= 1000 else 'Good' if self.runs >= 500 else 'Average'

    def __str__(self):
        return f"{self.name} | {self.jersey_no} | {self.runs} | {self.category()}"

    def display(self):
        print(self)

class Team:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        jersey_no = input("Jersey No: ")
        runs = float(input("Runs: "))
        self.records.append(Player(name, jersey_no, runs))

    def display(self):
        for record in self.records:
            record.display()

obj = Team()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
