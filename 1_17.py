# Assumed category cutoffs: (20000, 10000); not specified in question.
class Member:
    def __init__(self, name, membership_type, annual_fee):
        self.name = name
        self.membership_type = membership_type
        self.annual_fee = annual_fee

    def category(self):
        return 'Gold' if self.annual_fee >= 20000 else 'Silver' if self.annual_fee >= 10000 else 'Bronze'

    def __str__(self):
        return f"{self.name} | {self.membership_type} | {self.annual_fee} | {self.category()}"

    def display(self):
        print(self)

class Gym:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        membership_type = input("Membership Type: ")
        annual_fee = float(input("Annual Fee: "))
        self.records.append(Member(name, membership_type, annual_fee))

    def display(self):
        for record in self.records:
            record.display()

obj = Gym()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
