import re
with open("input.txt", encoding="utf-8") as f:
    text = f.read()
for word in dict.fromkeys(re.findall(r"\b\w+\b", text)):
    print(word)
