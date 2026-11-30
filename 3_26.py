import re
with open("input.txt", encoding="utf-8") as f:
    text = f.read()
for u in re.findall(r"https?://[^\s<>]+", text):
    print(u.rstrip(".,;!?"))
