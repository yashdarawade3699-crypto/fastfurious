import re
with open("input.txt", encoding="utf-8") as f:
    text = f.read()
old = input("Search word: ")
new = input("Replacement: ")
with open("output.txt", "w", encoding="utf-8") as f:
    f.write(re.sub(r"\b" + re.escape(old) + r"\b", lambda m: new, text))
