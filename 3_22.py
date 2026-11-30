import json
with open("students.json") as f:
    data = json.load(f)
data.append({"RollNo": int(input("Roll No: ")), "Name": input("Name: "), "Marks": int(input("Marks: "))})
with open("updated_students.json", "w") as f:
    json.dump(data, f, indent=4)
