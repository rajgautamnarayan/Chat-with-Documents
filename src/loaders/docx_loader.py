from docx import Document

def load_docx(file_path):
    """
    Extracts text from a DOCX file.
    Returns: list of dicts -> [{"page": 1, "text": "..."}]
    Note: DOCX has no reliable machine-readable page boundaries,
    so the entire document is treated as a single logical "page".
    """
    doc = Document(file_path)
    full_text = "\n".join(
        para.text.strip() for para in doc.paragraphs if para.text.strip()
    )

    if not full_text.strip():
        return []

    return [{"page": 1, "text": full_text}]