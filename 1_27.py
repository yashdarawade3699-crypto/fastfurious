# Assumed category cutoffs: (80, 50); not specified in question.
class Applicant:
    def __init__(self, name, application_id, score):
        self.name = name
        self.application_id = application_id
        self.score = score

    def category(self):
        return 'Merit List' if self.score >= 80 else 'Waiting List' if self.score >= 50 else 'Not Eligible'

    def __str__(self):
        return f"{self.name} | {self.application_id} | {self.score} | {self.category()}"

    def display(self):
        print(self)

class College:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        application_id = input("Application Id: ")
        score = float(input("Score: "))
        self.records.append(Applicant(name, application_id, score))

    def display(self):
        for record in self.records:
            record.display()

obj = College()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
