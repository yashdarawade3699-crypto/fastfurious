import re
n = input("Mobile number: ")
print("Valid mobile number" if re.fullmatch(r"[6-9]\d{9}", n) else "Invalid mobile number")
