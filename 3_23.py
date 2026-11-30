with open("source.txt", encoding="utf-8") as f:
    text = f.read()
with open("destination.txt", "w", encoding="utf-8") as f:
    f.write(text)
