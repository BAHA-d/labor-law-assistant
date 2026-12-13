import json

arts = {a["article"]: a for a in json.load(open("data/articles.json", encoding="utf-8"))}
seed = json.load(open("finetune/seed_questions.json", encoding="utf-8"))
ev = json.load(open("eval/questions.json", encoding="utf-8"))

eval_arts = {a for q in ev for a in q["articles"]}
seed_arts = {a for q in seed for a in q["articles"]}
print("عدد الأسئلة:", len(seed))
print("مواد مشتركة مع التقييم (مسموحة، بس تأكد إن الموقف مختلف):",
      sorted(seed_arts & eval_arts))

for i, q in enumerate(seed, 1):
    a = q["articles"][0]
    print(f"\n#{i} | مادة {a} | {arts[a]['title']}")
    print("السؤال:", q["question"])
    print("نص المادة:", arts[a]["text"][:350])