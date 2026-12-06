# 6.2 · Check answers against their evidence

## Goal

Test citations, unsupported questions, and conflicting passages separately from retrieval.

## Recording beats

**Open with:** A correct citation label does not prove that the answer is supported by that source.

1. **Explain the idea.** First check that retrieval found the expected evidence.
2. **Build the mental model.** Then check whether answer claims follow from that evidence.
3. **State the boundary.** Test missing evidence and conflicting sources as their own cases.
4. **Show it.** For one case, mark expected source, retrieved passage, answer claim, and citation. Then run an unsupported question.

## On-screen code

Use `src/travel_policy/rag.py` for answers and `src/travel_policy/evaluation.py` for expected source IDs.

Compare the `search` output with the `rag` output for the same question.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`check-answers-against-their-evidence.excalidraw`](diagrams/check-answers-against-their-evidence.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Evaluate retrieval and answer grounding as separate stages.

**Accessible description:** The evaluation checks evidence retrieval first, then claim support. It distinguishes retrieval misses from unsupported answers and successful grounded responses.

## Practice

Label one case as a retrieval miss, unsupported answer, citation mismatch, or pass.

**Success check:** The learner can identify which stage failed without using fluency as the correctness metric.

## Close and transition

Only add agentic search if evaluation shows the fixed path is too limited.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `6.2 Check answers against their evidence`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
