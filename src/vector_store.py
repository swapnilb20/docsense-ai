from langchain_chroma import Chroma
from langchain_core.documents import Document
from .embeddings import STEmbeddings
import json

def save_chunks(chunks):
    docs = []
    for ch in chunks:
        docs.append(Document(page_content=ch["summary"], metadata={
            "raw_text": ch["text"],
            "tables": ch["tables"]
        }))
    return docs

def create_vector_store(documents, db_path="db/chroma_db"):
    vec = Chroma.from_documents(
        documents=documents,
        embedding=STEmbeddings(),
        persist_directory=db_path,
        collection_metadata={"hnsw:space": "cosine"}
    )
    return vec
