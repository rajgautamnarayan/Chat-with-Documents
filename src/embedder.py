from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("intfloat/multilingual-e5-base")


def embed_chunks(chunks):
    """
    chunks: list of dicts [{"page":.., "chunk_id":.., "text":..}, ...]
    Returns: numpy array of shape (num_chunks, embedding_dim)
    """
    texts = [f"passage: {chunk['text']}" for chunk in chunks]
    embeddings = model.encode(texts, show_progress_bar=True, normalize_embeddings=True)
    return np.array(embeddings)