# Assumed category cutoffs: (50000, 25000); not specified in question.
class Policy:
    def __init__(self, policy_no, name, premium):
        self.policy_no = policy_no
        self.name = name
        self.premium = premium

    def category(self):
        return 'Gold' if self.premium >= 50000 else 'Silver' if self.premium >= 25000 else 'Bronze'

    def __str__(self):
        return f"{self.policy_no} | {self.name} | {self.premium} | {self.category()}"

    def display(self):
        print(self)

class InsuranceCompany:
    def __init__(self):
        self.records = []

    def add(self):
        policy_no = input("Policy No: ")
        name = input("Name: ")
        premium = float(input("Premium: "))
        self.records.append(Policy(policy_no, name, premium))

    def display(self):
        for record in self.records:
            record.display()

obj = InsuranceCompany()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
