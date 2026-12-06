from __future__ import annotations


MAX_QUESTION_LENGTH = 500
MAX_TOOL_CALLS_PER_RUN = 3


def validate_search_question(question: str) -> str:
    normalized = question.strip()
    if not normalized:
        raise ValueError("Ask a specific policy question.")
    if len(normalized) > MAX_QUESTION_LENGTH:
        raise ValueError(f"Keep the question under {MAX_QUESTION_LENGTH} characters.")
    return normalized


def demo_guardrail_paths() -> list[str]:
    outcomes = []
    for sample in ("", "Can I claim a taxi?", "x" * (MAX_QUESTION_LENGTH + 1)):
        try:
            valid = validate_search_question(sample)
        except ValueError as error:
            outcomes.append(f"Rejected safely: {error}")
        else:
            outcomes.append(f"Accepted read-only query: {valid}")
    outcomes.append(f"Tool-call budget: at most {MAX_TOOL_CALLS_PER_RUN} calls in one run")
    outcomes.append("Retries are not automatic in this demo; only classify known transient failures as retryable.")
    return outcomes
