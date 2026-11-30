class Course:
    def __init__(self, name, course_code, fee):
        self.name = name
        self.course_code = course_code
        self.fee = fee

    def __str__(self):
        return f"{self.name} | {self.course_code} | {self.fee}"

    def display(self):
        print(self)

class College:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        course_code = input("Course Code: ")
        fee = float(input("Fee: "))
        self.records.append(Course(name, course_code, fee))

    def display(self):
        for record in self.records:
            record.display()

obj = College()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
