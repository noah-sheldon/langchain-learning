# 7.2 · Stream messages and progress

## Goal

Return useful updates while the agent works and distinguish model output from tool updates.

## Recording beats

**Open with:** Streaming tokens can show that the model is speaking, but they do not always explain what the application is doing.

1. **Explain the idea.** Token streaming emits partial model output.
2. **Build the mental model.** Agent update streaming can show state changes such as tool calls and tool results.
3. **State the boundary.** A user interface should label progress clearly and handle errors and cancellation.
4. **Show it.** Run the local web UI. Identify a streamed model token, the policy-search progress update, and the completed answer.

## On-screen code

`src/travel_policy/web.py` sends LangChain `messages` and `updates` events to the small browser UI in `frontend/`.

Run `uv run travel-policy-web`, open `http://127.0.0.1:8000`, and ask `Can I take a train for an overnight trip?`.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`stream-messages-and-progress.excalidraw`](diagrams/stream-messages-and-progress.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Stream model tokens and agent state updates as different kinds of progress.

**Accessible description:** A request produces model tokens and tool state updates before it completes or fails. These event types should be presented as different UI states.

## Practice

Label the model response, tool action, and final completion as distinct events.

**Success check:** The UI does not describe a tool call as a final answer and can show a clear failure state.

## Close and transition

Some tool calls should pause until a person reviews them.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `7.2 Stream messages and progress`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
