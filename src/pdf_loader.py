from unstructured.partition.pdf import partition_pdf

def load_pdf(path: str):
    print(f"📄 Loading PDF: {path}")
    elements = partition_pdf(
        filename=path,
        strategy="hi_res",
        infer_table_structure=True,
        extract_image_block_types=["Image"],
        extract_image_block_to_payload=True
    )
    print(f"✔ Extracted {len(elements)} elements")
    return elements
