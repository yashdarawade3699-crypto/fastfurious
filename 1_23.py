# Assumed category cutoffs: (8, 6); not specified in question.
class Movie:
    def __init__(self, name, rating, ticket_price):
        self.name = name
        self.rating = rating
        self.ticket_price = ticket_price

    def category(self):
        return 'Blockbuster' if self.ticket_price >= 8 else 'Hit' if self.ticket_price >= 6 else 'Average'

    def __str__(self):
        return f"{self.name} | {self.rating} | {self.ticket_price} | {self.category()}"

    def display(self):
        print(self)

class Collection:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        rating = float(input("Rating: "))
        ticket_price = float(input("Ticket Price: "))
        self.records.append(Movie(name, rating, ticket_price))

    def display(self):
        for record in self.records:
            record.display()

obj = Collection()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
