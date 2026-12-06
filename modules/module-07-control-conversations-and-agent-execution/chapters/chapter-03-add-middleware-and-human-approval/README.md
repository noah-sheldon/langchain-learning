# 7.3 · Add middleware and human approval

## Goal

Apply cross-cutting controls and pause sensitive tool calls for human review.

## Recording beats

**Open with:** A prompt that says 'ask before writing' is not the same as an application-enforced approval gate.

1. **Explain the idea.** Middleware wraps model or tool execution with reusable controls.
2. **Build the mental model.** Human-in-the-loop middleware can interrupt before a named tool runs.
3. **State the boundary.** A checkpointer is required, and a real approval flow also needs a UI and durable state backend.
4. **Show it.** Use a simulated `propose_expense_claim` tool. Show the interrupt action, approval decision, and why this demo does not submit a real claim.

## On-screen code

`src/travel_policy/approval.py` demonstrates a simulated approval interrupt with an in-memory checkpointer.

Run `uv run travel-policy approval-demo`; choose approve or reject at the terminal prompt.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`add-middleware-and-human-approval.excalidraw`](diagrams/add-middleware-and-human-approval.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Persist the pending action and let a person approve or reject before execution.

**Accessible description:** The agent proposes a tool call. A checkpointer stores the pending state, a person reviews the request, and the tool runs only after approval.

## Practice

Mark which tool calls need approval and what exact information the reviewer must see.

**Success check:** The tool is not executed before an explicit approval decision; rejection stops the side effect.

## Close and transition

The application now has controls. Next, measure quality and inspect traces.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `7.3 Add middleware and human approval`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
