# 6.1 · Build a two-step RAG answer

## Goal

Retrieve passages in regular code, then send the question and evidence to the model.

## Recording beats

**Open with:** Keep retrieval and generation separate so each can be measured and debugged.

1. **Explain the idea.** RAG means retrieval-augmented generation: add retrieved information to a model's input.
2. **Build the mental model.** In a two-step design, application code always searches before calling the model.
3. **State the boundary.** The model should cite returned source IDs or say the evidence is missing.
4. **Show it.** Trace `answer_with_rag()` from question, through retrieval and prompt construction, to the model response.

## On-screen code

`src/travel_policy/rag.py` implements the fixed two-step RAG path.

Run `uv run travel-policy rag 'What receipt do I need for a taxi?'`.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`build-a-two-step-rag-answer.excalidraw`](diagrams/build-a-two-step-rag-answer.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** A fixed RAG path retrieves first, then generates from the question and evidence.

**Accessible description:** The application retrieves policy passages, combines the question with source-labeled evidence, asks the model to answer, and returns a cited answer or a no-evidence response.

## Practice

Answer a supported question and show the source ID used in the response.

**Success check:** The answer path searches first and passes retrieved evidence to the model as separate context.

## Close and transition

Now test whether each claim is supported by the evidence.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `6.1 Build a two-step RAG answer`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
