# 5.1 · Create embeddings and search an index

## Goal

Turn chunks into vectors, store their text and metadata, and retrieve by meaning.

## Recording beats

**Open with:** Keyword search finds matching words. Vector search can find related phrasing, but it still needs evaluation.

1. **Explain the idea.** An embedding model maps text to a vector representation.
2. **Build the mental model.** The vector store compares a query vector with stored document vectors.
3. **State the boundary.** The result must include the original text and metadata, not only a similarity score.
4. **Show it.** Follow `build_vector_store()` and then call `similarity_search()` for one plain-language policy question.

## On-screen code

`src/travel_policy/retrieval.py` builds an in-memory vector store from split documents.

With `.env` set, run `uv run travel-policy search 'Can I take a train for an overnight trip?'`.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`create-embeddings-and-search-an-index.excalidraw`](diagrams/create-embeddings-and-search-an-index.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Documents and questions use embeddings to retrieve passages with original text and source metadata.

**Accessible description:** Policy chunks are embedded and indexed. A question is embedded in the same vector space, then the store returns matching text and source metadata.

## Practice

Search three questions and inspect returned text, score if available, and source ID.

**Success check:** Each result contains original policy text and metadata, and the viewer knows that the store is rebuilt in memory.

## Close and transition

Before generation, inspect whether retrieval found the expected evidence.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `5.1 Create embeddings and search an index`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
