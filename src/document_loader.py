import os

try:
    from src.loaders.pdf_loader import load_pdf
    from src.loaders.pptx_loader import load_pptx
    from src.loaders.docx_loader import load_docx
    from src.loaders.txt_loader import load_txt
except ImportError:
    from loaders.pdf_loader import load_pdf
    from loaders.pptx_loader import load_pptx
    from loaders.docx_loader import load_docx
    from loaders.txt_loader import load_txt


def load_document(file_path):
    """
    Detects file type by extension and routes to the correct loader.
    Returns: list of dicts -> [{"page": N, "text": "..."}, ...]
    """
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return load_pdf(file_path)
    elif ext == ".pptx":
        return load_pptx(file_path)
    elif ext == ".docx":
        return load_docx(file_path)
    elif ext == ".txt":
        return load_txt(file_path)
    else:
        raise ValueError(f"Unsupported file type: {ext}")