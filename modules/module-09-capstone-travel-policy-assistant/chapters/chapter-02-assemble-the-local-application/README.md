# 9.2 · Assemble the local application

## Goal

Connect file loading, retrieval, grounded generation, a read-only tool, the agent, and a small teaching UI.

## Recording beats

**Open with:** The final application is the same components you built and inspected one at a time.

1. **Explain the idea.** The browser is a thin client; the Python application still owns the model, tools, retrieval, and approval rules.
2. **Build the mental model.** The UI displays streamed answer text separately from agent progress events.
3. **State the boundary.** The same local in-memory index and checkpointer keep this teaching version simple; they are not durable.
4. **Show it.** Start the browser UI and ask a policy question. Show the search status, streamed answer, source IDs, and a new conversation. Then try the simulated approval card and reject the proposed claim.

## On-screen code

The backend is in `src/travel_policy/` and `src/travel_policy/web.py`; the small interface is in `frontend/`; policies are in `data/policies/`.

Run `uv run travel-policy-web`, open `http://127.0.0.1:8000`, then ask a question and try the approval example. Keep `.env` and the server terminal out of the recording frame.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`assemble-the-local-application.excalidraw`](diagrams/assemble-the-local-application.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** A small browser client displays LangChain progress, evidence-backed answers, and human review.

**Accessible description:** A browser question enters a Python application and LangChain agent, which may call a read-only policy search tool. The app streams progress and answer text back to the browser, and a separate simulated action pauses for human review.

## Practice

Trace one browser question through the HTTP endpoint, LangChain stream, policy tool, retrieved evidence, and answer shown in the page.

**Success check:** The viewer can distinguish progress from answer text and can see the simulated tool pause until approval or rejection.

## Close and transition

A successful path is only one part of the review. Finish with failure and deployment boundaries.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `9.2 Assemble the local application`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
