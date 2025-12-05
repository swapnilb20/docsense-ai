import os
from dotenv import load_dotenv
import google.generativeai as genai
from src.pdf_loader import load_pdf
from src.chunker import create_chunks
from src.utils import extract_block_types
from src.summarizer import summarize_chunk
from src.vector_store import save_chunks, create_vector_store
from src.rag_answer import answer_query

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load and process
elements = load_pdf("data/uploads/sample.pdf")
chunks = create_chunks(elements)

processed = []
for c in chunks:
    d = extract_block_types(c)
    d["summary"] = summarize_chunk(d["text"], d["tables"])
    processed.append(d)

docs = save_chunks(processed)
db = create_vector_store(docs)

# Ask a question
query = "What are the two main components of Transformer architecture?"
res = answer_query(query, db.as_retriever().invoke(query))
print("\n🧠 Answer:\n", res)
