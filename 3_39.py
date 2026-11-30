import re
from collections import Counter
text = input("Sentence: ")
for word, count in Counter(re.findall(r"\b\w+\b", text)).items():
    if count > 1:
        print(word, count)
