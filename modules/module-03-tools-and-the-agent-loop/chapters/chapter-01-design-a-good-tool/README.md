# 3.1 · Design a good tool

## Goal

Use a narrow purpose, clear description, validated inputs, and limited outputs.

## Recording beats

**Open with:** Every tool expands what an agent can do, so keep each tool's job small.

1. **Explain the idea.** A tool is an application function exposed through a schema.
2. **Build the mental model.** The description guides the model's choice, but it does not enforce permissions.
3. **State the boundary.** Validate input and access in trusted application code, then return only useful fields.
4. **Show it.** Walk through `search_travel_policy` in `src/travel_policy/tools.py`. It reads only approved local documents.

## On-screen code

`src/travel_policy/tools.py` contains the read-only search tool. The actual retrieval remains a normal Python function.

Run `uv run travel-policy search 'What receipt do I need for a taxi?'` to inspect the tool's evidence without invoking a model.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`design-a-good-tool.excalidraw`](diagrams/design-a-good-tool.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** The application validates inputs and permissions before running a narrow read-only tool.

**Accessible description:** A model tool request flows through input validation and a permission check before an approved read-only search returns limited evidence.

## Practice

Write a tool description, input contract, permission check, and smallest useful return value.

**Success check:** The tool cannot book, approve, or modify travel and returns source IDs with evidence.

## Close and transition

The tool is ready. Next, connect it to a model-directed loop.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `3.1 Design a good tool`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
