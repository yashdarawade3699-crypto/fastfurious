import re
with open("emails.txt", encoding="utf-8") as f:
    text = f.read()
for word in re.findall(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", text):
    print(word)
