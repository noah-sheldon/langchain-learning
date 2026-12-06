# 5.3 · Evaluate retrieval quality

## Goal

Compare returned source IDs with expected sources on a fixed question set.

## Recording beats

**Open with:** Changing chunk size because one example looks better can make other questions worse.

1. **Explain the idea.** An evaluation case pairs a question with expected evidence.
2. **Build the mental model.** Recall at k asks whether expected evidence appears among the first k results.
3. **State the boundary.** Keep questions fixed while changing one retrieval setting at a time.
4. **Show it.** Run `evaluate_retrieval()` and inspect the expected and returned source IDs for every case.

## On-screen code

`src/travel_policy/evaluation.py` defines a small reviewable retrieval set.

Run `uv run travel-policy evaluate` after configuring the embedding provider key.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`evaluate-retrieval-quality.excalidraw`](diagrams/evaluate-retrieval-quality.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Use fixed expected source IDs to measure retrieval and make controlled changes.

**Accessible description:** A fixed question and expected source ID are compared with the top three retrieved passages. Record a pass or miss, then change one retrieval setting and rerun.

## Practice

Add one question, expected source ID, and a short rationale to the evaluation set.

**Success check:** The set reports which expected source appears in the top three; misses remain visible for review.

## Close and transition

With retrieval measured, add answer generation as a separate stage.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `5.3 Evaluate retrieval quality`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
