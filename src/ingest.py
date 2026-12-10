import json
from langchain_core.documents import Document
from langchain_community.vectorstores import Chroma
from embeddings import E5Embeddings

articles = json.load(open("data/articles.json", encoding="utf-8"))

docs = []
for a in articles:
    content = f'{a["title"]}\n{a["text"]}' if a["title"] else a["text"]
    docs.append(Document(
        page_content=content,
        metadata={"article": a["article"], "title": a["title"]},
    ))

db = Chroma.from_documents(
    docs, E5Embeddings(), persist_directory="chroma_db"
)
print("تم تخزين", len(docs), "مادة")