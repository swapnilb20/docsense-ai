<<<<<<< HEAD
# docsense-ai
=======
# 📘 DocSense AI  
> **AI-powered PDF Understanding, Search & Q/A using Unstructured + Chroma + Sentence Transformer + Gemini**

DocSense AI is a smart document assistant that can **read complex PDFs**, **extract text/tables**, **summarize intelligently**, and **answer questions** using a **searchable knowledge base** powered by **Vector Embeddings & RAG** (Retrieval-Augmented Generation).

---

## 🚀 Features

### ✨ Extraction
- Parses PDFs using **Unstructured**
- Extracts:
  - Text across multiple pages
  - Tables as structured HTML
  - (Images optional depending on your API)

### 🧠 AI Summarization
- Summarizes each chunk using **Gemini Flash (Free tier)**
- Converts extracted content into **searchable semantic summaries**
- Adds:
  - Keywords
  - Possible Q&A
  - Critical insights

### 🔎 Vector Search + RAG
- Stores summaries using **Chroma Vector DB**
- Uses **SentenceTransformer (MiniLM)** for embeddings
- Provides high-accuracy semantic search
- Answers user questions **only from PDF content**

### 🛠️ Stack
| Component | Tool |
|-----------|------|
| PDF Parsing | Unstructured |
| Summarization | **Google Gemini Flash (Free)** |
| Embeddings | **SentenceTransformer (MiniLM)** |
| Vector DB | **Chroma** |
| Q&A Engine | RAG (LLM + DB) |
| Language | Python |



Limitations

⚠️ Image understanding depends on your API access
(Current setup uses text-only Gemini Flash, so images can optionally be OCR-processed.)

⚠️ Highly mathematical PDFs may require custom parsing.
>>>>>>> 6127a23 (Initial commit: DocSense AI project)
