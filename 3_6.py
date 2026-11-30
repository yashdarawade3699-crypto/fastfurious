import re
text = input("Paragraph: ")
letter = input("Starting letter: ")
for word in re.findall(r"\b" + re.escape(letter) + r"\w*", text, re.I):
    print(word)
