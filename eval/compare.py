import json, glob

rows = []
for f in sorted(glob.glob("eval/results/*.json")):
    r = json.load(open(f, encoding="utf-8"))
    rows.append(r)

print(f"{'الاسم':<30}{'الموديل':<38}{'Hit@1':<8}{'Hit@3':<8}{'Hit@5':<8}{'MRR':<6}")
for r in rows:
    print(f"{r['name']:<30}{r['embedding_model']:<38}"
          f"{r['hit@1']:<8.0%}{r['hit@3']:<8.0%}{r['hit@5']:<8.0%}{r['mrr']:<6}")