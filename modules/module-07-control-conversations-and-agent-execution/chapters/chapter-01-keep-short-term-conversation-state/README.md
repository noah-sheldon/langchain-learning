# 7.1 · Keep short-term conversation state

## Goal

Use a thread ID and checkpointer to continue a conversation across separate calls.

## Recording beats

**Open with:** A message list in one request is not the same as conversation memory across requests.

1. **Explain the idea.** A checkpointer saves agent state at graph checkpoints.
2. **Build the mental model.** A stable thread ID tells the runtime which conversation to resume.
3. **State the boundary.** In-memory checkpoints are useful for a demo but disappear when the process exits.
4. **Show it.** Create one agent with `InMemorySaver`, invoke two messages with the same `thread_id`, then use a different ID.

## On-screen code

`src/travel_policy/session.py` demonstrates thread configuration. Persistent storage is intentionally left as a production extension.

Run `uv run travel-policy conversation-demo`.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`keep-short-term-conversation-state.excalidraw`](diagrams/keep-short-term-conversation-state.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** A thread ID selects checkpointed state so a later call can continue the conversation.

**Accessible description:** The first message creates checkpointed state for a thread. A later message with the same thread ID resumes that state; a different ID starts a separate conversation.

## Practice

Ask a follow-up with the same thread ID and compare it with a fresh thread.

**Success check:** The learner can explain what the thread ID selects and what is lost when the in-memory process stops.

## Close and transition

Once work has state, show the user what is happening while the agent runs.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `7.1 Keep short-term conversation state`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
