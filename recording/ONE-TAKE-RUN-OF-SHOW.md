# One-take run of show

Teach the course in order. Every lesson guide lives in its chapter folder and pairs with an editable Excalidraw board.

## Opening

Explain the goal: build a small assistant that answers questions from fictional travel policies. This is a learning app, not a real expense or travel system. Point viewers to the repository setup and behavior contract.

## Modules and pacing

| Module | Chapters | Recording goal |
| --- | --- | --- |
| 01 · Start with the problem | 1.1–1.3 | Explain the agent loop, decide when to use an agent, set up `uv`. |
| 02 · Models, prompts, and typed results | 2.1–2.3 | Call a model, provide separate context, validate structured output. |
| 03 · Tools and the agent loop | 3.1–3.3 | Design tools, use `create_agent`, bound execution. |
| 04 · Load and prepare policy documents | 4.1–4.3 | Load documents, preserve metadata, split text. |
| 05 · Create and test document search | 5.1–5.3 | Embed, retrieve, inspect evidence, measure retrieval. |
| 06 · Generate grounded answers | 6.1–6.3 | Build fixed RAG, check evidence, compare agentic retrieval. |
| 07 · Control conversations and agent execution | 7.1–7.3 | Add state, stream progress, add middleware and approval. |
| 08 · Quality, safety, and operations | 8.1–8.3 | Evaluate, inspect traces, apply guardrails. |
| 09 · Capstone: travel-policy assistant | 9.1–9.3 | Define behavior, assemble the app, review production gaps. |

## Useful local commands

```bash
uv run travel-policy --help
uv run travel-policy inspect-documents
uv run travel-policy inspect-chunks
uv run travel-policy search "Can I take a train for an overnight trip?"
uv run travel-policy rag "Can I take a train for an overnight trip?"
uv run travel-policy agent "Can I take a train for an overnight trip?"
uv run travel-policy evaluate
uv run travel-policy classify "Can I claim a taxi?"
uv run travel-policy stream "Can I take a train for an overnight trip?"
uv run travel-policy conversation-demo
uv run travel-policy approval-demo
uv run travel-policy guardrail-demo
uv run travel-policy-web
```

For the browser capstone, open `http://127.0.0.1:8000` after starting `travel-policy-web`.

Local document inspection and guardrail demonstrations do not call a provider. Search/evaluation use embeddings. Model, streaming, conversation, and approval commands call the chat model. Make that clear before running them. Calls may incur charges. Keep the browser open for the final capstone and show streamed progress, a source-backed answer, a new thread, and a rejected simulated action.

## Closing

Recap the path from a clear task boundary to retrieval, grounded responses, controlled tools, and evaluation. Point out the explicit production gaps in `docs/PRODUCTION-CHECKLIST.md`. Do not present the sample app as production ready.
