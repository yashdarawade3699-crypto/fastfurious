import re
with open("prices.txt", encoding="utf-8") as f:
    text = f.read()
for word in re.findall(r"₹[\d,]+(?:\.\d{2})?", text):
    print(word)
