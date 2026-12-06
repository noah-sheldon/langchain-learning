# 8.3 · Add approval and guardrails

## Goal

Minimize tool permissions, validate inputs, and require review for consequential actions.

## Recording beats

**Open with:** The safest action is the one the agent is not allowed to perform without a separate control.

1. **Explain the idea.** Use read-only tools when they meet the task.
2. **Build the mental model.** Treat model output and retrieved text as untrusted input.
3. **State the boundary.** Guardrails should be implemented in application code and tested against explicit failure cases.
4. **Show it.** Review the tool list, input checks, and approval demo. Map what happens on malformed input, missing evidence, and a rejected action.

## On-screen code

`src/travel_policy/tools.py`, `src/travel_policy/guardrails.py`, and `src/travel_policy/approval.py` show the boundaries.

Run `uv run travel-policy guardrail-demo` and `uv run travel-policy approval-demo`.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`add-approval-and-guardrails.excalidraw`](diagrams/add-approval-and-guardrails.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Validate at the application boundary and require approval before sensitive actions.

**Accessible description:** A request passes validation and uses the narrowest available tool. Sensitive actions pass through an approval gate, and the final result can be audited.

## Practice

For each tool, record its permissions, data exposed, failure response, and whether approval is required.

**Success check:** No prompt alone controls permissions; a rejected proposal cannot execute a side effect.

## Close and transition

Use these controls to set the capstone's behavior contract.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `8.3 Add approval and guardrails`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
