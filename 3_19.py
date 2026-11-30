import re
with open("mobile_numbers.txt", encoding="utf-8") as f:
    text = f.read()
for word in re.findall(r"\b[6-9]\d{9}\b", text):
    print(word)
