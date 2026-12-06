# 3.2 · Build an agent with create_agent

## Goal

Assemble a model, tools, and instructions into a tool-using agent.

## Recording beats

**Open with:** An agent is the model and tool loop packaged with an execution runtime.

1. **Explain the idea.** `create_agent` receives a model, tools, and a system prompt.
2. **Build the mental model.** The runtime records messages, executes tool calls, and returns a final state.
3. **State the boundary.** Inspect that state instead of assuming every run used the tool or found evidence.
4. **Show it.** Follow `build_agent()` in `src/travel_policy/agent.py`, then trace the messages returned from `ask_agent()`.

## On-screen code

`src/travel_policy/agent.py` constructs the agent and invokes it with a user message.

Run `uv run travel-policy agent 'Can I take a train for an overnight trip?'`.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`build-an-agent-with-create-agent.excalidraw`](diagrams/build-an-agent-with-create-agent.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** The agent alternates between model decisions and application-owned tool execution.

**Accessible description:** The LangChain agent receives messages and tools, calls the model, executes requested tools, adds results to state, and returns a final answer when the model stops requesting tools.

## Practice

Ask one policy question and identify the model message, tool call, tool result, and final message.

**Success check:** The viewer can explain what `create_agent` receives and where tool execution occurs.

## Close and transition

An agent loop needs limits and useful failure behavior.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `3.2 Build an agent with create_agent`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
