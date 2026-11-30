# Assumed category cutoffs: (2000, 1000); not specified in question.
class Consumer:
    def __init__(self, name, consumer_id, bill):
        self.name = name
        self.consumer_id = consumer_id
        self.bill = bill

    def category(self):
        return 'High Usage' if self.bill >= 2000 else 'Moderate Usage' if self.bill >= 1000 else 'Low Usage'

    def __str__(self):
        return f"{self.name} | {self.consumer_id} | {self.bill} | {self.category()}"

    def display(self):
        print(self)

class WaterBoard:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        consumer_id = input("Consumer Id: ")
        bill = float(input("Bill: "))
        self.records.append(Consumer(name, consumer_id, bill))

    def display(self):
        for record in self.records:
            record.display()

obj = WaterBoard()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
