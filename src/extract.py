from pypdf import PdfReader

reader = PdfReader("data/raw/law.pdf")
print("عدد الصفحات:", len(reader.pages))

pages = []
for page in reader.pages:
    pages.append(page.extract_text() or "")

text = "\n".join(pages)

with open("data/raw/law.txt", "w", encoding="utf-8") as f:
    f.write(text)

print("عدد الأحرف:", len(text))
print("---- أول 500 حرف ----")
print(text[:500])