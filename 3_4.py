keyword = input("Keyword: ")
with open("input.txt") as f:
    for line in f:
        if keyword in line:
            print(line.strip())
