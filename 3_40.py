with open("lines.txt") as f:
    lines = f.read().splitlines()
if lines:
    i, line = max(enumerate(lines, 1), key=lambda x: len(x[1]))
    print("Longest line:", line)
    print("Line number:", i)
