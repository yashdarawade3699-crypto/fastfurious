import re
email = input("Email: ")
print("Valid email address." if re.fullmatch(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+", email) else "Invalid email address.")
