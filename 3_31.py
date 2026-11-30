import re
with open("websites.txt", encoding="utf-8") as f:
    text = f.read()
urls = [u.rstrip(".,;!?") for u in re.findall(r"https?://[^\s<>]+", text)]
with open("urls.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(urls))
