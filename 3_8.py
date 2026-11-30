with open("input.txt") as f:
    lines = f.readlines()
print("Total number of lines:", len(lines))
with open("output.txt", "w") as f:
    f.writelines(lines[:2])
