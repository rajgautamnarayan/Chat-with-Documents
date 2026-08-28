import streamlit as st
import os
from src.document_loader import load_document
from src.chunker import chunk_all_pages
from src.embedder import embed_chunks
from src.vectorstore import build_index, save_index, load_index
from src.qa_chain import get_answer

st.set_page_config(
    page_title="Chat with Document",
    page_icon="📄",
    layout="wide"
)

INDEX_PATH = "data/vectorstore/faiss_index.bin"
METADATA_PATH = "data/vectorstore/chunks_metadata.pkl"

SUPPORTED_TYPES = ["pdf", "pptx", "docx", "txt"]

# ---------- Session State Initialization ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "doc_processed" not in st.session_state:
    st.session_state.doc_processed = False

if "doc_name" not in st.session_state:
    st.session_state.doc_name = None

# ---------- Sidebar: Upload & Process ----------
with st.sidebar:
    st.title("📄 Chat with Document")
    st.markdown("Upload a PDF, PPTX, DOCX, or TXT file and ask questions about its content — in any language.")
    st.divider()

    uploaded_file = st.file_uploader("Upload your document", type=SUPPORTED_TYPES)

    if uploaded_file is not None:
        if st.button("Process Document", type="primary", use_container_width=True):
            os.makedirs("data/raw_pdfs", exist_ok=True)

save_path = os.path.join("data/raw_pdfs", uploaded_file.name)

with open(save_path, "wb") as f:
    f.write(uploaded_file.getbuffer())

            with st.status("Processing your document...", expanded=True) as status:
                st.write("Extracting text...")
                pages = load_document(save_path)

                st.write("Splitting text into chunks...")
                chunks = chunk_all_pages(pages)

                st.write(f"Generating multilingual embeddings for {len(chunks)} chunks...")
                embeddings = embed_chunks(chunks)

                st.write("Building search index...")
                index = build_index(embeddings)
                save_index(index, chunks, INDEX_PATH, METADATA_PATH)

                status.update(label="Document processed successfully!", state="complete")

            st.session_state.doc_processed = True
            st.session_state.doc_name = uploaded_file.name
            st.session_state.messages = []

    if st.session_state.doc_processed:
        st.success(f"Ready: **{st.session_state.doc_name}**")

    st.divider()
    if st.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ---------- Main Chat Area ----------
st.header("Ask questions about your document")

if not st.session_state.doc_processed:
    st.info("👈 Upload and process a document from the sidebar to get started.")
else:
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            if msg["role"] == "assistant" and "sources" in msg:
                with st.expander("Sources"):
                    for page in msg["sources"]:
                        st.caption(f"📄 Page/Slide {page}")

    user_query = st.chat_input("Ask a question about the document, in any language...")

    if user_query:
        st.session_state.messages.append({"role": "user", "content": user_query})
        with st.chat_message("user"):
            st.markdown(user_query)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                answer, retrieved_chunks = get_answer(user_query, INDEX_PATH, METADATA_PATH)
                st.markdown(answer)

                pages = sorted(set(c["page"] for c in retrieved_chunks))
                with st.expander("Sources"):
                    for page in pages:
                        st.caption(f"📄 Page/Slide {page}")

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "sources": pages
        })
