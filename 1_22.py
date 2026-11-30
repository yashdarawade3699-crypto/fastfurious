# Assumed category cutoffs: (1000,); not specified in question.
class Participant:
    def __init__(self, name, registration_no, fee):
        self.name = name
        self.registration_no = registration_no
        self.fee = fee

    def category(self):
        return 'VIP' if self.fee >= 1000 else 'Regular'

    def __str__(self):
        return f"{self.name} | {self.registration_no} | {self.fee} | {self.category()}"

    def display(self):
        print(self)

class Event:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        registration_no = input("Registration No: ")
        fee = float(input("Fee: "))
        self.records.append(Participant(name, registration_no, fee))

    def display(self):
        for record in self.records:
            record.display()

obj = Event()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
