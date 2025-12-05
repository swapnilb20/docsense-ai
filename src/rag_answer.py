import google.generativeai as genai
import json

def answer_query(query, chunks):
    prompt = f"Answer the following only based on provided context:\n\n❓ {query}\n\n📄 CONTEXT:\n"

    for ch in chunks:
        prompt += f"\n{ch.metadata['raw_text']}\n"

    model = genai.GenerativeModel("models/gemini-flash-latest", generation_config={"temperature": 0.2})
    return model.generate_content(prompt).text
