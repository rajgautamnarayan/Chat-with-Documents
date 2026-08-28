from sentence_transformers import SentenceTransformer

try:
    from src.vectorstore import load_index
except ImportError:
    from vectorstore import load_index

model = SentenceTransformer("intfloat/multilingual-e5-base")


def retrieve(query, index_path, metadata_path, top_k=3):
    """
    query: user's question (string), in any supported language
    Returns: list of top_k relevant chunks with their similarity scores
    """
    index, chunks = load_index(index_path, metadata_path)

    query_embedding = model.encode([f"query: {query}"], normalize_embeddings=True)

    scores, indices = index.search(query_embedding, top_k)

    results = []
    for rank, idx in enumerate(indices[0]):
        chunk = chunks[idx]
        results.append({
            "page": chunk["page"],
            "text": chunk["text"],
            "similarity": scores[0][rank]
        })

    return results



if __name__ == "__main__":
    query = "What mobile apps do students use for learning English?"

    results = retrieve(
        query,
        "data/vectorstore/faiss_index.bin",
        "data/vectorstore/chunks_metadata.pkl",
        top_k=3
    )

    print(f"Query: {query}\n")
    for i, r in enumerate(results, start=1):
        print(f"--- Result {i} (Page {r['page']}, Similarity: {r['similarity']:.4f}) ---")
        print(r["text"][:200], "...\n")