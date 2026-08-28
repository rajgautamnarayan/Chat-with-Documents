def load_txt(file_path):
    """
    Extracts text from a plain .txt file.
    Returns: list of dicts -> [{"page": 1, "text": "..."}]
    """
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    if not content.strip():
        return []

    return [{"page": 1, "text": content.strip()}]