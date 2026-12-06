# 9.1 · Define scope and test cases

## Goal

Write the assistant's job, allowed sources, refusal conditions, and measurable success criteria.

## Recording beats

**Open with:** A capstone starts with a behavior contract, not with another prompt.

1. **Explain the idea.** State the users and policy questions in scope.
2. **Build the mental model.** Name the approved sources and the behavior when no source answers.
3. **State the boundary.** Define acceptance cases before tuning the system.
4. **Show it.** Open `docs/BEHAVIOR-CONTRACT.md` and walk through an in-scope question, unsupported request, and action the assistant must not take.

## On-screen code

`docs/BEHAVIOR-CONTRACT.md` and `src/travel_policy/evaluation.py` define the starting contract and checks.

No provider call required. Review the contract and evaluation cases before running the app.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`define-scope-and-test-cases.excalidraw`](diagrams/define-scope-and-test-cases.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** A behavior contract connects user needs and allowed sources to measurable acceptance cases.

**Accessible description:** User needs and approved sources define a behavior contract, which becomes concrete evaluation cases and an acceptance decision.

## Practice

Write one-page scope, source, refusal, and success criteria for the assistant.

**Success check:** A reviewer can decide whether each sample request is allowed and how success will be measured.

## Close and transition

Now connect the components that satisfy the contract.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `9.1 Define scope and test cases`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
