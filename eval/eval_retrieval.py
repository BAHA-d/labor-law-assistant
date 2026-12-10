import json, sys
sys.path.append("src")
from langchain_community.vectorstores import Chroma
from embeddings import E5Embeddings

db = Chroma(persist_directory="chroma_db", embedding_function=E5Embeddings())
questions = json.load(open("eval/questions.json", encoding="utf-8"))

# نتجاهل الأسئلة خارج القانون هون
qs = [q for q in questions if q["articles"]]
hits = {1: 0, 3: 0, 5: 0}
misses = []

for q in qs:
    docs = db.similarity_search(q["question"], k=5)
    got = [d.metadata["article"] for d in docs]
    for k in hits:
        if any(a in got[:k] for a in q["articles"]):
            hits[k] += 1
    if not any(a in got for a in q["articles"]):
        misses.append((q["question"], q["articles"], got))

n = len(qs)
print("عدد الأسئلة:", n)
for k, v in hits.items():
    print(f"Hit@{k}: {v}/{n} = {v/n:.0%}")

print("\nأسئلة ما رجع لها الجواب الصحيح ضمن أول 5:")
for question, expected, got in misses:
    print(" -", question, "| المتوقع:", expected, "| الراجع:", got)