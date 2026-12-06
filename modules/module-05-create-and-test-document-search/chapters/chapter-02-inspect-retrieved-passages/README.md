# 5.2 · Inspect retrieved passages

## Goal

Read the passages that search actually returned and trace missing evidence to the right stage.

## Recording beats

**Open with:** A fluent answer can hide a retrieval failure. Inspect the evidence before blaming the model.

1. **Explain the idea.** Top-k returns a fixed number of candidates, even when none answer the question.
2. **Build the mental model.** A score or rank is not proof that the passage is sufficient.
3. **State the boundary.** A missing expected source can come from loading, chunking, embeddings, query phrasing, or the index.
4. **Show it.** Compare a supported question with an unrelated question and review the actual passage text.

## On-screen code

`src/travel_policy/retrieval.py` returns Documents. The `search` CLI prints source IDs with passages.

Run one supported and one unsupported question with `uv run travel-policy search ...`.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`inspect-retrieved-passages.excalidraw`](diagrams/inspect-retrieved-passages.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Check source evidence in the retrieved passages before evaluating the answer.

**Accessible description:** A test question retrieves ranked passages. The expected source ID is checked first; missing evidence sends debugging back to the pipeline, while present evidence moves to answer review.

## Practice

Record whether the expected source is present before evaluating generated text.

**Success check:** The learner labels a retrieval miss separately from an answer-generation error.

## Close and transition

A fixed question set makes retrieval changes measurable.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `5.2 Inspect retrieved passages`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
