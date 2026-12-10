import re
import json

text = open("data/raw/law.txt", encoding="utf-8").read()

pattern = re.compile(r"^[ \t]*المادة[ \t]*\(?(\d+)\)?[ \t]*$", re.MULTILINE)
matches = list(pattern.finditer(text))

def split_title(chunk):
    """آخر سطر قصير بدون نقطة بنهايته = عنوان المادة اللي بعدها"""
    lines = [l.strip() for l in chunk.strip().splitlines() if l.strip()]
    if lines and len(lines[-1]) <= 60 and not lines[-1].endswith((".", ":", "،")):
        return " ".join(lines[:-1]), lines[-1]
    return " ".join(lines), ""

articles = []
current_title = ""

for i, m in enumerate(matches):
    start = m.end()
    end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
    body, next_title = split_title(text[start:end])
    body = re.sub(r"\s+", " ", body).strip()
    articles.append({
        "article": int(m.group(1)),
        "title": current_title,
        "text": body,
    })
    current_title = next_title

nums = [a["article"] for a in articles]
print("عدد المواد:", len(articles))
print("مواد بدون عنوان:", [a["article"] for a in articles if not a["title"]])

with open("data/articles.json", "w", encoding="utf-8") as f:
    json.dump(articles, f, ensure_ascii=False, indent=2)