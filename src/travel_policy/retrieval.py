from __future__ import annotations

from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_openai import OpenAIEmbeddings

from travel_policy.config import embedding_model_name, required_api_key
from travel_policy.documents import load_policy_documents, split_policy_documents


def build_vector_store() -> InMemoryVectorStore:
    """Build a fresh in-memory index; useful for teaching, not durable storage."""
    embeddings = OpenAIEmbeddings(
        model=embedding_model_name(),
        api_key=required_api_key(),
    )
    store = InMemoryVectorStore(embeddings)
    store.add_documents(split_policy_documents(load_policy_documents()))
    return store


def search_policy(question: str, limit: int = 3) -> list[Document]:
    store = build_vector_store()
    return store.similarity_search(question, k=limit)


def format_evidence(documents: list[Document]) -> str:
    if not documents:
        return "No matching policy evidence was found."
    return "\n\n".join(
        f"[{doc.metadata.get('source_id', 'unknown')} | {doc.metadata.get('title', 'Untitled')}]\n"
        f"{doc.page_content}"
        for doc in documents
    )
