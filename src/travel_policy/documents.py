from __future__ import annotations

from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from travel_policy.config import POLICY_DIR


def load_policy_documents(directory: Path = POLICY_DIR) -> list[Document]:
    """Load Markdown files and keep stable source details for later citations."""
    documents: list[Document] = []
    for path in sorted(directory.glob("*.md")):
        text = path.read_text(encoding="utf-8").strip()
        if not text:
            continue
        documents.append(
            Document(
                page_content=text,
                metadata={"source_id": path.stem, "title": path.stem.replace("-", " ").title()},
            )
        )
    if not documents:
        raise RuntimeError(f"No Markdown policy files found in {directory}.")
    return documents


def split_policy_documents(documents: list[Document]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=650,
        chunk_overlap=100,
        add_start_index=True,
    )
    return splitter.split_documents(documents)
