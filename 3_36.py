import pandas as pd
df = pd.read_csv("students.csv")
df[["Name", "RollNo", "Marks"]].to_csv("selected_students.csv", index=False)
