import pandas as pd
df = pd.read_csv("students.csv")
print("Average Marks:", df["Marks"].mean())
