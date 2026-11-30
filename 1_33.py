class Student:
    def __init__(self, name, room_no, fee, category):
        self.name = name
        self.room_no = room_no
        self.fee = fee
        self.category = category

    def __str__(self):
        return f"{self.name} | {self.room_no} | {self.fee} | {self.category}"

    def display(self):
        print(self)

class Hostel:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        room_no = input("Room No: ")
        fee = float(input("Fee: "))
        category = input("Single/Double/Triple Sharing: ")
        self.records.append(Student(name, room_no, fee, category))

    def display(self):
        for record in self.records:
            record.display()

obj = Hostel()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
