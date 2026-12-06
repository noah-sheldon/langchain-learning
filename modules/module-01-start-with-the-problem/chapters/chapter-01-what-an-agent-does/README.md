# 1.1 · What an agent does

## Goal

Trace how a model chooses and calls a tool, then decides what to do next.

## Recording beats

**Open with:** A model cannot inspect your private policy files unless the application gives it a way to do so.

1. **Explain the idea.** The model chooses a next action from the messages and tool descriptions it can see.
2. **Build the mental model.** The application validates and executes the tool call. The model does not directly run your Python function.
3. **State the boundary.** The result returns to the model, which may answer or request another tool call.
4. **Show it.** Draw one overnight-travel question as messages, a tool request, a result, and a final answer. Do not introduce LangChain APIs yet.

## On-screen code

No runnable code is needed for this design lesson. The capstone boundary is documented in `docs/ARCHITECTURE.md`.

No API call. Use the whiteboard and the fictional policy files in `data/policies/`.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`what-an-agent-does.excalidraw`](diagrams/what-an-agent-does.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** The model proposes a tool call; application code runs it and returns the result.

**Accessible description:** A left-to-right flow from a user question through a model decision and application-owned tool execution to evidence, then a final answer or another model turn.

## Practice

Draw the tool loop for a travel question and mark which steps are controlled by your application.

**Success check:** The learner can point to the model decision, application tool execution, tool result, and stopping condition.

## Close and transition

Next, decide whether the task needs this loop at all.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `1.1 What an agent does`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
