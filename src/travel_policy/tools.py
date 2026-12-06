from __future__ import annotations

from langchain.tools import tool

from travel_policy.retrieval import format_evidence, search_policy


@tool
def search_travel_policy(question: str) -> str:
    """Search the approved local travel policies for evidence about a travel question."""
    if not question.strip():
        return "The search question is empty. Ask a specific travel-policy question."
    matches = search_policy(question)
    return format_evidence(matches)
