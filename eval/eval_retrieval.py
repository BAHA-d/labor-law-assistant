import json, sys, os, argparse
from datetime import datetime

sys.path.append("src")
from langchain_community.vectorstores import Chroma
from embeddings import E5Embeddings, MODEL_NAME

parser = argparse.ArgumentParser()
parser.add_argument("--name", required=True, help="اسم التجربة مثل baseline_small")
parser.add_argument("--k", type=int, default=5)
args = parser.parse_args()

db = Chroma(persist_directory="chroma_db", embedding_function=E5Embeddings())
questions = json.load(open("eval/questions.json", encoding="utf-8"))
qs = [q for q in questions if q["articles"]]

hits = {1: 0, 3: 0, 5: 0}
rr_sum = 0
details = []

for q in qs:
    docs = db.similarity_search(q["question"], k=args.k)
    got = [d.metadata["article"] for d in docs]
    rank = next((i + 1 for i, a in enumerate(got) if a in q["articles"]), None)
    for k in hits:
        if rank is not None and rank <= k:
            hits[k] += 1
    rr_sum += 1 / rank if rank else 0
    details.append({
        "question": q["question"],
        "expected": q["articles"],
        "got": got,
        "rank": rank,
    })

n = len(qs)
result = {
    "name": args.name,
    "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
    "embedding_model": MODEL_NAME,
    "k": args.k,
    "num_questions": n,
    "hit@1": round(hits[1] / n, 3),
    "hit@3": round(hits[3] / n, 3),
    "hit@5": round(hits[5] / n, 3),
    "mrr": round(rr_sum / n, 3),
    "details": details,
}

os.makedirs("eval/results", exist_ok=True)
path = f"eval/results/{args.name}.json"
json.dump(result, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

print(f"Hit@1={result['hit@1']:.0%}  Hit@3={result['hit@3']:.0%}  "
      f"Hit@5={result['hit@5']:.0%}  MRR={result['mrr']}")
print("تم الحفظ في:", path)
print("\nأسئلة فشلت:")
for d in details:
    if d["rank"] is None:
        print(" -", d["question"], "| المتوقع:", d["expected"], "| الراجع:", d["got"])