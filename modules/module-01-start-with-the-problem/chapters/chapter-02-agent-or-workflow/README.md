# 1.2 · Agent or workflow?

## Goal

Compare a fixed sequence with a model-controlled loop and place autonomy only where it helps.

## Recording beats

**Open with:** If your program already knows every step, an agent may add cost without adding useful capability.

1. **Explain the idea.** A workflow follows steps selected by code.
2. **Build the mental model.** An agent lets a model choose among allowed next actions when the request is uncertain.
3. **State the boundary.** Most useful applications mix both: code owns boundaries, while a model handles language-dependent choices.
4. **Show it.** Take the request 'Can I claim a taxi?' Compare a fixed search-then-answer path with an agent that may decide whether to search.

## On-screen code

No framework code yet. Compare the two paths in `docs/ARCHITECTURE.md` before reaching for `create_agent`.

No API call. Use the same question for both designs.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`agent-or-workflow.excalidraw`](diagrams/agent-or-workflow.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Use a fixed workflow when code can select the steps; use an agent for uncertain choices.

**Accessible description:** A decision diagram compares a deterministic workflow with a model-controlled agent, then shows that permissions and side effects remain application-owned in both cases.

## Practice

Mark which steps in a travel-policy assistant need language understanding and which should remain regular code.

**Success check:** The learner gives one reason to choose a workflow and one reason to use an agent for this task.

## Close and transition

Once the task boundary is clear, set up a reproducible project.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `1.2 Agent or workflow?`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
