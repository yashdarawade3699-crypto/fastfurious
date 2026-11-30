import pandas as pd
df = pd.read_json("students.json")
df.to_csv("students.csv", index=False)
