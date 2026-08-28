import faiss
import numpy as np
import pickle


def build_index(embeddings):
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatIP(dimension)
    index.add(embeddings)
    return index


def save_index(index, chunks, index_path, metadata_path):
    """
    FAISS index ko disk pe save karta hai, aur chunks (text + page info) ko alag save karta hai.
    """
    faiss.write_index(index, index_path)
    with open(metadata_path, "wb") as f:
        pickle.dump(chunks, f)


def load_index(index_path, metadata_path):
    """
    Saved FAISS index aur chunks metadata wapas load karta hai.
    """
    index = faiss.read_index(index_path)
    with open(metadata_path, "rb") as f:
        chunks = pickle.load(f)
    return index, chunks


if __name__ == "__main__":
    try:
        from src.document_loader import load_document
        from src.chunker import chunk_all_pages
        from src.embedder import embed_chunks
    except ImportError:
        from document_loader import load_document
        from chunker import chunk_all_pages
        from embedder import embed_chunks

    pages = load_document("data/raw_pdfs/EJ1172284.pdf")
    chunks = chunk_all_pages(pages)
    embeddings = embed_chunks(chunks)
    

    index = build_index(embeddings)
    print(f"FAISS index built. Total vectors in index: {index.ntotal}")

    save_index(
        index,
        chunks,
        "data/vectorstore/faiss_index.bin",
        "data/vectorstore/chunks_metadata.pkl"
    )
    print("Index and metadata saved to data/vectorstore/")

    # Quick sanity check - reload and confirm
    loaded_index, loaded_chunks = load_index(
        "data/vectorstore/faiss_index.bin",
        "data/vectorstore/chunks_metadata.pkl"
    )
    print(f"Reloaded index has {loaded_index.ntotal} vectors and {len(loaded_chunks)} chunk records.")