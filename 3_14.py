import re
with open("input.txt", encoding="utf-8") as f:
    text = f.read()
with open("cleaned.txt", "w", encoding="utf-8") as f:
    f.write(re.sub(r" {2,}", " ", text))
