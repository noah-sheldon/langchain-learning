# Evaluate retrieval and answers

The retrieval exercise checks whether expected source documents appear among the top search results for a small, fixed set of questions. It is a regression signal, not proof that every answer is correct.

For a real application, separate at least these questions:

1. Did retrieval return relevant evidence? Track recall at a chosen `k`, and inspect failures by question.
2. Is the generated answer supported by the retrieved evidence? Score faithfulness and answer relevance with reviewed examples.
3. Did the application follow its behavior contract? Check refusals, citations, permissions, and error handling.

Keep a versioned evaluation set with realistic and adversarial cases. Review model-graded results with people. A score can help find regressions, but it cannot replace a clear acceptance rule.

The local command `uv run travel-policy evaluate` checks the sample source IDs. It uses embeddings and therefore needs `OPENAI_API_KEY`.
