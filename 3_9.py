with open("input.txt") as f:
    lines = f.readlines()
with open("cleaned.txt", "w") as f:
    for line in lines:
        if line.strip():
            f.write(line)
