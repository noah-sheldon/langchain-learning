# 9.3 · Review failures and prepare for deployment

## Goal

Use evaluations and traces to review the prototype and list the work still required before production.

## Recording beats

**Open with:** A working local prototype is not a production service.

1. **Explain the idea.** Review supported, unsupported, and failure cases against the behavior contract.
2. **Build the mental model.** The in-memory store, local data, and terminal approval are teaching choices, not deployment architecture.
3. **State the boundary.** Before production, define access control, persistent storage, monitoring, budgets, data retention, and operational ownership.
4. **Show it.** Run retrieval evaluation, show one failure, and explain one item from `docs/PRODUCTION-CHECKLIST.md` that remains open.

## On-screen code

Review `docs/ARCHITECTURE.md`, `docs/EVALUATION.md`, and `docs/PRODUCTION-CHECKLIST.md`.

Run `uv run travel-policy evaluate`; show a supported case and one deliberately unsupported question.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`review-failures-and-prepare-for-deployment.excalidraw`](diagrams/review-failures-and-prepare-for-deployment.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Use evaluation results and known failures to decide what must change before deployment.

**Accessible description:** The local prototype is evaluated, failures are inspected, production gaps are prioritized, and a concrete next engineering step is selected.

## Practice

Present the app, one failure, its trace or evidence path, and the next production change.

**Success check:** The learner distinguishes a local teaching project from a production-ready system and can name specific gaps.

## Close and transition

End the series by pointing viewers to the next course: explicit orchestration with LangGraph.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `9.3 Review failures and prepare for deployment`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
