with open("input.txt", encoding="utf-8") as f:
    text = f.read()
print("Lines:", len(text.splitlines()))
print("Words:", len(text.split()))
print("Characters:", len(text))
