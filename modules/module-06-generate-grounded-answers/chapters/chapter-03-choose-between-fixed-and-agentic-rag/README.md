# 6.3 · Choose between fixed and agentic RAG

## Goal

Use evaluation results to decide whether model-controlled search solves a real use case.

## Recording beats

**Open with:** Agentic RAG adds a search decision. It is not automatically more accurate than fixed RAG.

1. **Explain the idea.** Fixed RAG searches on every request.
2. **Build the mental model.** Agentic RAG lets the model decide whether or how to search.
3. **State the boundary.** Compare both on the same cases, including greetings and unsupported questions, and measure extra calls and latency.
4. **Show it.** Run the fixed path and agent path on the same three questions, then compare whether each needed a search.

## On-screen code

Compare `src/travel_policy/rag.py` and `src/travel_policy/agent.py`.

Use the same query for `uv run travel-policy rag ...` and `uv run travel-policy agent ...`.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`choose-between-fixed-and-agentic-rag.excalidraw`](diagrams/choose-between-fixed-and-agentic-rag.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Compare fixed and agentic RAG on the same cases and keep the simpler design that passes.

**Accessible description:** The same evaluation set runs against fixed RAG and agentic RAG. Compare quality, extra searches, latency, and cost before choosing a design.

## Practice

Choose the simpler design that passes your reviewed evaluation cases.

**Success check:** The decision names a measured benefit that justifies the added agent loop, or keeps fixed RAG.

## Close and transition

The agent can now manage a conversation, not only a single request.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `6.3 Choose between fixed and agentic RAG`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
