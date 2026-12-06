# 8.2 · Trace an agent run

## Goal

Inspect model calls, tool inputs, outputs, latency, and errors across one run.

## Recording beats

**Open with:** When an agent gives a poor answer, inspect the run before changing its prompt.

1. **Explain the idea.** A trace shows the sequence of nested operations for one request.
2. **Build the mental model.** Inputs and outputs in traces may contain sensitive data.
3. **State the boundary.** Enable hosted tracing only after setting retention, access, and data-handling expectations.
4. **Show it.** Enable the optional LangSmith environment settings only after reviewing the privacy note. Compare the trace with the local console output.

## On-screen code

`docs/TRACE-REVIEW.md` lists the steps and data boundaries; tracing is opt-in in `.env.example`.

Leave tracing off by default. If you explicitly enable it, run one synthetic policy query and inspect the model and tool spans.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`trace-an-agent-run.excalidraw`](diagrams/trace-an-agent-run.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** A trace connects one request to its model calls, tools, outputs, latency, and errors.

**Accessible description:** Nested spans show a request, model call, tool call, tool result, and answer so an engineer can inspect latency and failure location.

## Practice

Use a trace to find one unnecessary tool call or locate the first stage where evidence was lost.

**Success check:** The reviewer can identify model, tool, and error spans and knows what data leaves the local process.

## Close and transition

Use the evaluation and trace together, then tighten the application's safety boundaries.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `8.2 Trace an agent run`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
