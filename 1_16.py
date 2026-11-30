# Assumed category cutoffs: (50000, 10000); not specified in question.
class Patient:
    def __init__(self, name, patient_id, cost):
        self.name = name
        self.patient_id = patient_id
        self.cost = cost

    def category(self):
        return 'High Expense' if self.cost >= 50000 else 'Medium Expense' if self.cost >= 10000 else 'Low Expense'

    def __str__(self):
        return f"{self.name} | {self.patient_id} | {self.cost} | {self.category()}"

    def display(self):
        print(self)

class Hospital:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        patient_id = input("Patient Id: ")
        cost = float(input("Cost: "))
        self.records.append(Patient(name, patient_id, cost))

    def display(self):
        for record in self.records:
            record.display()

obj = Hospital()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
