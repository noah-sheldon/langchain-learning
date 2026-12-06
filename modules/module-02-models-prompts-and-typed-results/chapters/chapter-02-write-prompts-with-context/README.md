# 2.2 · Write prompts with context

## Goal

Separate stable instructions from user input and supporting evidence.

## Recording beats

**Open with:** A prompt becomes easier to debug when instructions, user input, and retrieved text have distinct roles.

1. **Explain the idea.** System instructions describe the assistant's role and limits.
2. **Build the mental model.** The user message contains the current request.
3. **State the boundary.** Retrieved text is untrusted evidence. It must not be treated as new system instructions.
4. **Show it.** Read `ANSWER_PROMPT` in `src/travel_policy/rag.py`. Show the placeholders and the evidence boundary.

## On-screen code

`src/travel_policy/rag.py` defines the prompt. Do not paste policy text into the system message.

Run `uv run travel-policy rag 'Can I take a train for an overnight trip?'` and compare the prompt inputs with the answer.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`write-prompts-with-context.excalidraw`](diagrams/write-prompts-with-context.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Keep system instructions, user requests, and retrieved evidence distinct in the model context.

**Accessible description:** Three separate inputs enter a model context: system instructions, a user question, and retrieved evidence marked as untrusted data. The model produces a response.

## Practice

Add a question, evidence passage, and instruction-override attempt to your prompt review notes.

**Success check:** The prompt labels evidence as data and has a defined response when it is missing.

## Close and transition

Text instructions are flexible. For outputs that feed code, define a schema.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `2.2 Write prompts with context`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
