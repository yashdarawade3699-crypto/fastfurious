class Student:
    def __init__(self, name, roll_no, fee_paid, category):
        self.name = name
        self.roll_no = roll_no
        self.fee_paid = fee_paid
        self.category = category

    def __str__(self):
        return f"{self.name} | {self.roll_no} | {self.fee_paid} | {self.category}"

    def display(self):
        print(self)

class School:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        roll_no = input("Roll No: ")
        fee_paid = float(input("Fee Paid: "))
        category = input("Paid/Pending: ")
        self.records.append(Student(name, roll_no, fee_paid, category))

    def display(self):
        for record in self.records:
            record.display()

obj = School()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
