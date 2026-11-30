class Subscriber:
    def __init__(self, name, subscription_id, fee, category):
        self.name = name
        self.subscription_id = subscription_id
        self.fee = fee
        self.category = category

    def __str__(self):
        return f"{self.name} | {self.subscription_id} | {self.fee} | {self.category}"

    def display(self):
        print(self)

class Agency:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        subscription_id = input("Subscription Id: ")
        fee = float(input("Fee: "))
        category = input("Annual/Half-Yearly/Monthly: ")
        self.records.append(Subscriber(name, subscription_id, fee, category))

    def display(self):
        for record in self.records:
            record.display()

obj = Agency()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
