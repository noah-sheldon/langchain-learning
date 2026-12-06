# 4.3 · Split documents into useful chunks

## Goal

Choose chunk boundaries and overlap so passages keep context and source metadata.

## Recording beats

**Open with:** A passage that is too small loses context. A passage that is too large can bury the answer.

1. **Explain the idea.** A text splitter creates passages from larger documents.
2. **Build the mental model.** Overlap carries some boundary context into the next passage.
3. **State the boundary.** Chunk size is a starting point to evaluate, not a universal best value.
4. **Show it.** Run `split_policy_documents()` and inspect passage text, source IDs, and start indexes.

## On-screen code

`src/travel_policy/documents.py` configures `RecursiveCharacterTextSplitter`.

Run `uv run travel-policy inspect-chunks` and compare one policy before and after splitting.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`split-documents-into-useful-chunks.excalidraw`](diagrams/split-documents-into-useful-chunks.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Chunks carry source metadata, and overlap preserves some context across boundaries.

**Accessible description:** One long policy is split into two passages. Both retain the source ID, and a small overlap preserves boundary context.

## Practice

Change one splitter setting, inspect the same policy question, and record what context changed.

**Success check:** Every chunk retains source metadata, and the chosen size is described as an evaluated starting point.

## Close and transition

The chunks are ready to embed and store for search.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `4.3 Split documents into useful chunks`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
