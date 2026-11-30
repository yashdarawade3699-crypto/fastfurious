class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def category(self):
        return "Premium" if self.price >= 1000 else "Standard" if self.price >= 500 else "Basic"

    def __str__(self):
        return f"{self.title} | {self.author} | {self.price} | {self.category()}"

    def display(self):
        print(self)

class Library:
    def __init__(self):
        self.records = []

    def add(self):
        title = input("Title: ")
        author = input("Author: ")
        price = float(input("Price: "))
        self.records.append(Book(title, author, price))

    def display(self):
        for record in self.records:
            record.display()

obj = Library()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
