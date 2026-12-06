from __future__ import annotations

from dataclasses import dataclass

from travel_policy.retrieval import search_policy


@dataclass(frozen=True)
class RetrievalCase:
    question: str
    expected_source_id: str


RETRIEVAL_CASES = [
    RetrievalCase("Can I take a train for an overnight trip?", "overnight-travel"),
    RetrievalCase("What receipt do I need for a taxi?", "local-transport"),
    RetrievalCase("Can I claim a meal while travelling?", "meals-and-expenses"),
]


def evaluate_retrieval() -> tuple[int, int, list[tuple[RetrievalCase, bool, list[str]]]]:
    results: list[tuple[RetrievalCase, bool, list[str]]] = []
    for case in RETRIEVAL_CASES:
        docs = search_policy(case.question, limit=3)
        source_ids = [str(doc.metadata.get("source_id", "")) for doc in docs]
        results.append((case, case.expected_source_id in source_ids, source_ids))
    passed = sum(1 for _, is_pass, _ in results if is_pass)
    return passed, len(results), results
