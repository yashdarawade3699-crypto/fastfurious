# Assumed category cutoffs: (1000, 500); not specified in question.
class Album:
    def __init__(self, name, singer, price):
        self.name = name
        self.singer = singer
        self.price = price

    def category(self):
        return 'Platinum' if self.price >= 1000 else 'Gold' if self.price >= 500 else 'Silver'

    def __str__(self):
        return f"{self.name} | {self.singer} | {self.price} | {self.category()}"

    def display(self):
        print(self)

class MusicLibrary:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        singer = input("Singer: ")
        price = float(input("Price: "))
        self.records.append(Album(name, singer, price))

    def display(self):
        for record in self.records:
            record.display()

obj = MusicLibrary()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
