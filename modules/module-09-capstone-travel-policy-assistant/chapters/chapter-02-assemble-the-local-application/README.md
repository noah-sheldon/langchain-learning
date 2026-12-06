# 9.2 · Assemble the local application

## Goal

Connect file loading, retrieval, grounded generation, a read-only tool, and the agent.

## Recording beats

**Open with:** The final application is the same components you built and inspected one at a time.

1. **Explain the idea.** The CLI is the entry point, not the reasoning engine.
2. **Build the mental model.** Document loading, retrieval, generation, and agent execution are separate modules.
3. **State the boundary.** A local in-memory index keeps the demo simple but rebuilds on every command.
4. **Show it.** Run the four CLI paths: help, search, fixed RAG, and agent. Point each command to its module.

## On-screen code

The complete app is in `src/travel_policy/`; policies are in `data/policies/`.

Run `uv run travel-policy --help`, `search`, `rag`, `agent`, and `evaluate` with the appropriate `.env` setup.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`assemble-the-local-application.excalidraw`](diagrams/assemble-the-local-application.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** The CLI connects document loading, retrieval, fixed RAG or an agent, and a cited response.

**Accessible description:** A CLI request flows through policy loading and chunking, retrieves evidence, selects fixed RAG or the agent, and returns an answer with a source ID.

## Practice

Run one complete policy question and trace it from CLI input to evidence and answer.

**Success check:** The answer includes a source ID or an explicit no-evidence response; no write action is available.

## Close and transition

A successful path is only one part of the review. Finish with failure and deployment boundaries.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `9.2 Assemble the local application`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
