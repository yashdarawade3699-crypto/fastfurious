# Assumed category cutoffs: (20, 5); not specified in question.
class Player:
    def __init__(self, name, jersey_no, goals):
        self.name = name
        self.jersey_no = jersey_no
        self.goals = goals

    def category(self):
        return 'Star Player' if self.goals >= 20 else 'Regular Player' if self.goals >= 5 else 'Beginner'

    def __str__(self):
        return f"{self.name} | {self.jersey_no} | {self.goals} | {self.category()}"

    def display(self):
        print(self)

class Club:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        jersey_no = input("Jersey No: ")
        goals = float(input("Goals: "))
        self.records.append(Player(name, jersey_no, goals))

    def display(self):
        for record in self.records:
            record.display()

obj = Club()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
