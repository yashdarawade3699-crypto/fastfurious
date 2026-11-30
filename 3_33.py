import json
with open("employees.json") as f:
    data = json.load(f)
limit = float(input("Salary limit: "))
for e in data:
    if e["Salary"] > limit:
        print(e["Name"], "-", e["Salary"])
