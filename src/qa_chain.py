import os
from dotenv import load_dotenv
from groq import Groq
try:
    from src.retriever import retrieve
except ImportError:
    from retriever import retrieve

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def build_prompt(query, retrieved_chunks):
    context = "\n\n".join(
        [f"[Page {chunk['page']}]: {chunk['text']}" for chunk in retrieved_chunks]
    )

    prompt = f"""You are a helpful assistant that answers questions strictly based on the provided context from a document.

Context:
{context}

Question: {query}

Instructions:
- Answer only using the information given in the context above.
- If the answer is not present in the context, say "I couldn't find this information in the document."
- Mention the page/slide number(s) your answer is based on.
- The context may be in a different language than the question — that is expected. Extract and use the information regardless of its source language.
- Language of your answer: By default, always answer in English, regardless of what language the question itself is written in (including Hinglish or any other mixed/non-English phrasing of the question).
- EXCEPTION: If the user's question explicitly requests a specific output language (e.g., "answer in Nepali", "Hindi mein batao", "reply in French"), then respond in that requested language instead of English. Only override the English default when such an explicit request is present.

Answer:"""

    return prompt


def get_answer(query, index_path, metadata_path, top_k=3):
    """
    Poora RAG pipeline: retrieve + prompt + LLM call
    """
    retrieved_chunks = retrieve(query, index_path, metadata_path, top_k)
    prompt = build_prompt(query, retrieved_chunks)

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    answer = response.choices[0].message.content
    return answer, retrieved_chunks



if __name__ == "__main__":
    query = "What mobile apps do students use for learning English?"

    answer, chunks = get_answer(
        query,
        "data/vectorstore/faiss_index.bin",
        "data/vectorstore/chunks_metadata.pkl"
    )

    print(f"Question: {query}\n")
    print(f"Answer:\n{answer}\n")
    print("--- Sources used ---")
    for c in chunks:
        print(f"Page {c['page']}")