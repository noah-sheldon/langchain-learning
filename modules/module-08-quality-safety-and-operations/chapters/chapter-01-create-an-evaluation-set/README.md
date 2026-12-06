# 8.1 · Create an evaluation set

## Goal

Write representative questions, expected evidence, and explicit failure cases.

## Recording beats

**Open with:** A demo question proves the path runs. It does not prove the assistant works across its intended use.

1. **Explain the idea.** An evaluation set is a reviewed collection of representative inputs and expected behavior.
2. **Build the mental model.** Measure retrieval and answer quality separately.
3. **State the boundary.** Include no-evidence, conflicting evidence, and adversarial inputs rather than only easy questions.
4. **Show it.** Review `RETRIEVAL_CASES`, then add an answer-review rubric with expected citations and refusal behavior.

## On-screen code

`src/travel_policy/evaluation.py` contains retrieval cases; `docs/EVALUATION.md` explains how to expand them.

Run `uv run travel-policy evaluate` and inspect each case rather than relying only on the aggregate.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`create-an-evaluation-set.excalidraw`](diagrams/create-an-evaluation-set.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Compare each system run with reviewed expectations and retain failures for improvement.

**Accessible description:** An evaluation case pairs inputs with expected evidence, runs the system, reviews its output, and records a pass or a change to make.

## Practice

Add one failure case and state what evidence should be returned or why the app should decline.

**Success check:** Each evaluation row has an input, expected evidence or behavior, and a reviewable pass rule.

## Close and transition

When a case fails, a trace can show which step caused the failure.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `8.1 Create an evaluation set`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
