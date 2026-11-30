import re
with open("story.txt", encoding="utf-8") as f:
    text = f.read()
words = re.findall(r"\b\w*(?:ing|ed)\b", text, re.I)
with open("matching_words.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(words))
