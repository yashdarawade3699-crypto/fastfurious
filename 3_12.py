import re
with open("addresses.txt", encoding="utf-8") as f:
    text = f.read()
for word in re.findall(r"\b[1-9]\d{5}\b", text):
    print(word)
