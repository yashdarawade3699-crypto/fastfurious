import pandas as pd
df = pd.read_csv("products.csv")
row = df.loc[df["Price"].idxmax()]
print("Most Expensive Product:", row["ProductName"])
print("Price:", row["Price"])
