import pandas as pd
df = pd.read_csv("students.csv")
for _, row in df[df["Marks"] > 75].iterrows():
    print(row["Name"], "-", row["Marks"])
