from langchain_core.embeddings import Embeddings
from sentence_transformers import SentenceTransformer

MODEL_NAME = "intfloat/multilingual-e5-small"

class E5Embeddings(Embeddings):
    """موديل e5 بيحتاج بادئة: passage للمواد و query للأسئلة"""
    def __init__(self, name=MODEL_NAME):
        self.model = SentenceTransformer(name)

    def embed_documents(self, texts):
        return self.model.encode(
            ["passage: " + t for t in texts], normalize_embeddings=True
        ).tolist()

    def embed_query(self, text):
        return self.model.encode(
            "query: " + text, normalize_embeddings=True
        ).tolist()