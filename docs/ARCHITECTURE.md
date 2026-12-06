# Capstone architecture

The capstone separates four jobs and adds a small browser interface:

1. **Load** Markdown files into LangChain `Document` objects with source metadata.
2. **Retrieve** relevant passages from an in-memory vector store.
3. **Answer** from retrieved evidence and cite source IDs, or say evidence is missing.
4. **Control** optional tool use through a LangChain agent with a read-only search tool.

The browser client calls a local FastAPI app. It displays model text separately from agent progress and can pause a simulated claim tool for human approval.

The local vector store is rebuilt for each command. This keeps the course easy to reset and avoids teaching persistence before retrieval works. It is not a production storage design.

The agent cannot book, approve, or modify travel. The sample policies are fictional. Do not use this project to make real travel or expense decisions.

## Main data path

```text
Markdown policies
  -> Document(text + source metadata)
  -> text chunks
  -> embeddings
  -> in-memory vector store
  -> retrieved evidence
  -> fixed RAG answer or agent decision
  -> cited answer or explicit no-evidence response
```

The browser path is:

```text
browser UI
  -> local FastAPI endpoint
  -> LangChain agent + in-memory thread checkpointer
  -> messages stream (answer text) + updates stream (agent progress)
  -> browser displays each event
```

## What changes before production

- Replace in-memory storage with a durable, access-controlled index.
- Enforce source-level authorization before retrieval.
- Add deletion, versioning, and re-indexing behavior.
- Evaluate with a representative, reviewed dataset.
- Add timeouts, retries, rate limits, spend controls, and monitoring.
- Review trace retention and data residency before enabling hosted tracing.
- Use human approval for consequential actions. The sample claim tool is simulated and has no external effect.
