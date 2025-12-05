import json

def extract_block_types(chunk):
    data = {"text": chunk.text, "tables": []}

    if hasattr(chunk, "metadata") and hasattr(chunk.metadata, "orig_elements"):
        for el in chunk.metadata.orig_elements:
            if type(el).__name__ == "Table":
                table = getattr(el.metadata, "text_as_html", getattr(el, "text", ""))
                data["tables"].append(table)

    return data
