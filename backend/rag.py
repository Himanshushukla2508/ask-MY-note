"""
rag.py: Reads notes.txt, splits it into chunks, turns them into
embeddings and lets us search for the most relevant chunks.
"""
from pathlib import Path

from langchain_core.vectorstores import InMemoryVectorStore
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

NOTES_FILE = Path(__file__).parent / "notes.txt"


# Loads the notes, chunks them and stores their embeddings in memory
def build_store():
    text = NOTES_FILE.read_text(encoding="utf-8")
    splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
    chunks = splitter.split_text(text)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    store = InMemoryVectorStore(embedding=embeddings)
    store.add_texts(chunks)
    return store


# Built once when the server starts
store = build_store()


# Returns the 3 chunks closest in meaning to the query
def find_notes(query):
    results = store.similarity_search(query, k=3)
    return "\n\n".join(doc.page_content for doc in results)
