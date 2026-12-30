# Chat with Documents

A multilingual document question-answering application using a direct retrieval-augmented generation pipeline for PDF, PPTX, DOCX and TXT files.

## Architecture

```mermaid
flowchart LR
 D[Uploaded file] --> L[Format loader]
 L --> C[Text chunks]
 C --> E[Multilingual E5 embeddings]
 E --> F[FAISS index]
 Q[Question] --> E2[Query embedding]
 E2 --> F
 F -->|Top 3 chunks| G[Groq LLM]
 G --> A[Answer and source references]
```

Normalized multilingual embeddings enable retrieval across languages; the generator receives the retrieved context and page or slide references when available. The prompt instructs it to report insufficient context instead of guessing; this is not a guarantee of factual grounding.

## Local setup

```bash
python -m venv .venv
# Activate .venv for your OS.
pip install -r requirements.txt
streamlit run app.py
```

Add `GROQ_API_KEY=` to an uncommitted .env file. Initial model loading requires downloading multilingual-e5-base. See [embedding code](https://github.com/rajgautamnarayan/Chat-with-Documents/blob/main/src/embedder.py) and [retrieval/generation chain](https://github.com/rajgautamnarayan/Chat-with-Documents/blob/main/src/qa_chain.py).

## Limitations and next steps

- Shared on-disk index/cache paths make this a local prototype, not a secure multi-user document service. Use synthetic files only.
- Replace unsafe deserialization patterns with a safe format, isolate temporary storage per user/session, add upload limits and cleanup, and handle failed parsing and provider errors.
- Build multilingual retrieval and citation evaluation fixtures, test irrelevant/wrong-language questions and prompt injection, document dependency versions; not yet independently executed.
- Capture a sanitized screenshot and validated example of page-backed answering after testing. No live demo link is proposed until inference succeeds.
