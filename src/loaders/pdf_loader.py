from pypdf import PdfReader

def load_pdf(file_path):
    """
    PDF file se text extract karta hai, page-wise.
    Returns: list of dicts -> [{"page": 1, "text": "..."}, {"page": 2, "text": "..."}]
    """
    reader = PdfReader(file_path)
    pages_data = []

    for page_num, page in enumerate(reader.pages, start=1):
        text = page.extract_text()

        if text and text.strip():
            pages_data.append({
                "page": page_num,
                "text": text.strip()
            })

    return pages_data


if __name__ == "__main__":
    result = load_pdf("data/raw_pdfs/sample.pdf")
    print(f"Total pages with text: {len(result)}")
    print(result[0])