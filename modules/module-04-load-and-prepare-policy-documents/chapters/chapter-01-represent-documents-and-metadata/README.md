# 4.1 · Represent documents and metadata

## Goal

Pair text with source IDs and titles so later results can be traced and cited.

## Recording beats

**Open with:** If a passage loses its source identity during ingestion, the final answer cannot cite it reliably.

1. **Explain the idea.** LangChain `Document` stores `page_content` and metadata.
2. **Build the mental model.** The text is the evidence. Metadata identifies its source and can support filtering or citations.
3. **State the boundary.** Keep only metadata you can justify and safely use.
4. **Show it.** Construct one `Document` from a policy passage and inspect `page_content` and `metadata` separately.

## On-screen code

`src/travel_policy/documents.py` creates documents with `source_id` and `title`.

Run `uv run travel-policy inspect-documents` to display loaded source IDs and a short text preview.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`represent-documents-and-metadata.excalidraw`](diagrams/represent-documents-and-metadata.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Keep passage text and source identity together throughout retrieval and citation.

**Accessible description:** A Markdown source produces document text and source metadata, which travel together through retrieval so the answer can cite the correct source.

## Practice

Create one Document from a sample policy and verify its stable source ID.

**Success check:** Text and source metadata remain distinct and the source ID survives later chunking.

## Close and transition

Now load actual Markdown files instead of creating a document by hand.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `4.1 Represent documents and metadata`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
