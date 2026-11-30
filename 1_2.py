class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def category(self):
        return "A" if self.salary >= 80000 else "B" if self.salary >= 60000 else "C" if self.salary >= 40000 else "D"

    def __str__(self):
        return f"{self.name} | {self.emp_id} | {self.salary} | {self.category()}"

    def display(self):
        print(self)

class Company:
    def __init__(self):
        self.records = []

    def add(self):
        name = input("Name: ")
        emp_id = input("Emp Id: ")
        salary = float(input("Salary: "))
        self.records.append(Employee(name, emp_id, salary))

    def display(self):
        for record in self.records:
            record.display()

obj = Company()
while True:
    ch = input("1.Add 2.Display 3.Exit: ")
    if ch == "1":
        obj.add()
    elif ch == "2":
        obj.display()
    elif ch == "3":
        break
