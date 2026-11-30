import re
p = input("Password: ")
if len(p) >= 8 and re.search(r"[a-z]", p) and re.search(r"[A-Z]", p) and re.search(r"[0-9]", p) and re.search(r"[^\w\s]", p):
    print(p, "- Valid password")
else:
    print(p, "- Invalid password")
