import json
with open("products.json") as f:
    data = json.load(f)
total = 0
for p in data:
    value = p["Quantity"] * p["Price"]
    print(p["Product"], value)
    total += value
print("Total Value of All Products:", total)
