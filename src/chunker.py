def chunk_text(page_text, page_num, chunk_size=500, overlap=50):
    """
    Ek page ke text ko chhote chunks mein todta hai, overlap ke saath.
    Returns: list of dicts -> [{"page": N, "chunk_id": 0, "text": "..."}, ...]
    """
    chunks = []
    start = 0
    chunk_id = 0

    while start < len(page_text):
        end = start + chunk_size
        chunk_piece = page_text[start:end].strip()

        if chunk_piece:
            chunks.append({
                "page": page_num,
                "chunk_id": chunk_id,
                "text": chunk_piece
            })
            chunk_id += 1

        start = end - overlap

    return chunks


def chunk_all_pages(pages_data, chunk_size=500, overlap=50):
    """
    pdf_loader se aayi pages_data (saare pages) ko chunk karta hai.
    Returns: flat list of all chunks (across all pages)
    """
    all_chunks = []
    for page in pages_data:
        page_chunks = chunk_text(page["text"], page["page"], chunk_size, overlap)
        all_chunks.extend(page_chunks)
    return all_chunks


if __name__ == "__main__":
    from pdf_loader import load_pdf

    pages = load_pdf("data/raw_pdfs/sample.pdf")   # apna actual filename daalo
    chunks = chunk_all_pages(pages)

    print(f"Total chunks created: {len(chunks)}")
    print(chunks[0])
    print(chunks[1])