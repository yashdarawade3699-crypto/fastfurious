import re
text = input("Date: ")
for d, m, y in re.findall(r"\b(\d{2})/(\d{2})/(\d{4})\b", text):
    print("Day:", d, "\nMonth:", m, "\nYear:", y)
