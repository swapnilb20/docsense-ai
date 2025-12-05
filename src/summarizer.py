import google.generativeai as genai
import json
import os

def summarize_chunk(text, tables):
    model = genai.GenerativeModel(
        model_name="models/gemini-flash-latest",
        generation_config={"temperature": 0.2}
    )

    prompt = f"""
    Create a **searchable detailed summary**.

    📌 Content:
    {text}
    """

    if tables:
        for i, table in enumerate(tables):
            prompt += f"\n📊 TABLE {i+1}:\n{table}\n"

    prompt += """
    🔍 OUTPUT MUST CONTAIN:
    - Key facts & numbers
    - Main topic
    - Searchable keywords / synonyms
    - Possible questions user might ask
    """

    res = model.generate_content(prompt)
    return res.text.strip()
