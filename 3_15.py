import json
with open("students.json") as f:
    data = json.load(f)
for s in data["students"]:
    print(s["name"])
