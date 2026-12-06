# 4.2 · Load policy files into Documents

## Goal

Read local Markdown files and preserve each file's name as source metadata.

## Recording beats

**Open with:** Retrieval begins with correct ingestion. A powerful model cannot recover text that the loader never read.

1. **Explain the idea.** Read files with an explicit encoding.
2. **Build the mental model.** Use a stable filename-based identifier for the sample corpus.
3. **State the boundary.** Make ingestion visible by listing which sources loaded and rejecting an empty corpus.
4. **Show it.** Step through `load_policy_documents()` and inspect all three files under `data/policies/`.

## On-screen code

`src/travel_policy/documents.py` reads the files and creates LangChain Documents.

Run `uv run travel-policy inspect-documents`.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`load-policy-files-into-documents.excalidraw`](diagrams/load-policy-files-into-documents.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** Load each policy, create a Document, and fail clearly when no source was read.

**Accessible description:** Markdown policy files are read as UTF-8, converted into Documents with metadata, checked for empty input, and listed as loaded sources.

## Practice

Add a short Markdown policy and confirm its source ID and text appear in the loader output.

**Success check:** The new file appears exactly once with a non-empty text body and stable source ID.

## Close and transition

Long documents need manageable passages. Next, split without losing their metadata.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `4.2 Load policy files into Documents`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
