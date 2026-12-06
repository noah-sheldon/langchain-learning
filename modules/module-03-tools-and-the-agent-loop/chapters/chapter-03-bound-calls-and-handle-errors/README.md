# 3.3 · Bound calls and handle errors

## Goal

Set execution limits, retry temporary failures carefully, and return safe errors.

## Recording beats

**Open with:** A tool loop without limits can waste time and money or keep retrying a broken operation.

1. **Explain the idea.** Set a maximum model-call count and a timeout for slow work.
2. **Build the mental model.** Retry only failures that may recover, and cap attempts.
3. **State the boundary.** Return safe messages for invalid input, access denial, exhausted retries, and provider failures.
4. **Show it.** Show the guardrail path in `src/travel_policy/guardrails.py` and compare a transient error with invalid input.

## On-screen code

`src/travel_policy/guardrails.py` contains explicit input checks, attempt limits, and failure categories.

Run `uv run travel-policy guardrail-demo` to see the controlled error paths without making an external call.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`bound-calls-and-handle-errors.excalidraw`](diagrams/bound-calls-and-handle-errors.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Validate requests, bound attempts, and stop with a useful failure when limits are reached.

**Accessible description:** A request is validated and checked against call and time limits. It runs or retries while permitted, then stops safely on invalid input or exhausted attempts.

## Practice

Add a call limit, timeout, and one safe fallback to the agent's execution checklist.

**Success check:** The app stops after its limit and does not convert every exception into a success answer.

## Close and transition

Tools can search only what the application has loaded. Next, prepare the policy documents.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `3.3 Bound calls and handle errors`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
