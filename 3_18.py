import re
from collections import Counter
with open("input.txt", encoding="utf-8") as f:
    text = f.read()
counts = Counter(re.findall(r"\b\w+\b", text.lower()))
with open("word_frequency.txt", "w") as f:
    for word, count in counts.items():
        f.write(f"{word}: {count}\n")
