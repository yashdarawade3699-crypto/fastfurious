import pandas as pd
df = pd.read_csv("sales.csv")
df["Total"] = df["Quantity"] * df["Price"]
print(df.groupby("Product", sort=False)["Total"].sum())
print("Grand Total Sales:", df["Total"].sum())
