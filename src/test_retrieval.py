from langchain_community.vectorstores import Chroma
from embeddings import E5Embeddings

db = Chroma(persist_directory="chroma_db", embedding_function=E5Embeddings())

questions = [
    "كم يوم إجازة سنوية يستحق العامل؟",
    "كم ساعة عمل في اليوم؟",
    "هل يحق لصاحب العمل فصلي بدون إنذار؟",
    "كيف تحسب مكافأة نهاية الخدمة؟",
]

for q in questions:
    print("\nالسؤال:", q)
    for doc in db.similarity_search(q, k=4):
        print("  - مادة", doc.metadata["article"], "|", doc.metadata["title"])