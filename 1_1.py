class Resident:
    def __init__(self, name, flat_no, fee, category):
        self.name = name
        self.flat_no = flat_no
        self.fee = fee
        self.category = category

    def __str__(self):
        return f"{self.name} | {self.flat_no} | {self.fee} | {self.category}"

    def display(self):
        print(self)

class Society:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        flat_no = input("Flat No: ")
        fee = float(input("Fee: "))
        category = input("Paid/Pending: ")
        self.records.append(Resident(name, flat_no, fee, category))

    def display(self):
        for record in self.records:
            record.display()

obj = Society()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
