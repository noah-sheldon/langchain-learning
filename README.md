# LangChain from First Principles: Agents and RAG

A recording-ready code companion for the [LangChain agents and RAG course](https://www.noahsheldon.dev/courses/langchain-agents-rag).

The course builds one local travel-policy assistant, from a first model call to retrieval, grounded answers, a controlled agent, evaluation, and a production-readiness review. It has **9 modules and 27 chapters**. Each chapter has a recording guide, a focused code demo or source pointers, and an Excalidraw board for the concepts that benefit from drawing.

## Start here

1. Install Python 3.12 and [uv](https://docs.astral.sh/uv/).
2. Clone this repository and run `uv sync --locked`.
3. Copy `.env.example` to `.env` and add your OpenAI API key. Never commit `.env`.
4. Run `uv run travel-policy --help`.
5. Run `uv run travel-policy-web` and open `http://127.0.0.1:8000` to use the capstone UI.
6. Open `recording/ONE-TAKE-RUN-OF-SHOW.md` before recording.

The code uses Python, `pyproject.toml`, and `uv`. The lockfile records the exact resolved package versions. Set `OPENAI_MODEL` and `OPENAI_EMBEDDING_MODEL` in `.env` if you want to use different currently supported models.

## Course map

| Module | Chapters | Outcome |
| --- | --- | --- |
| 01 · Start with the problem | 1.1–1.3 | Explain the agent loop, choose agent or workflow, set up the project |
| 02 · Models, prompts, and typed results | 2.1–2.3 | Call a model, shape context, validate structured output |
| 03 · Tools and the agent loop | 3.1–3.3 | Build narrow tools, use `create_agent`, bound work and errors |
| 04 · Load and prepare policy documents | 4.1–4.3 | Preserve document metadata, load Markdown, split useful chunks |
| 05 · Create and test document search | 5.1–5.3 | Embed, retrieve, inspect, and evaluate evidence retrieval |
| 06 · Generate grounded answers | 6.1–6.3 | Build fixed RAG, check evidence, compare fixed and agentic retrieval |
| 07 · Control conversations and agent execution | 7.1–7.3 | Add thread state, streaming, middleware, and approval boundaries |
| 08 · Quality, safety, and operations | 8.1–8.3 | Evaluate behavior, inspect traces, add guardrails |
| 09 · Capstone: travel-policy assistant | 9.1–9.3 | Define scope, assemble the app, review failures and deployment gaps |

## The capstone app

The final app reads the small Markdown policies in `data/policies/`. It supports:

```bash
uv run travel-policy search "Can I take a train for an overnight trip?"
uv run travel-policy rag "Can I take a train for an overnight trip?"
uv run travel-policy agent "Can I take a train for an overnight trip?"
uv run travel-policy evaluate
```

Document inspection and the guardrail demo run locally. Search and retrieval evaluation call the embedding provider. Classification, RAG, agent, streaming, conversation, and approval demos call the chat model. Provider calls may incur API charges. Only use the fictional sample policies in this repository when enabling tracing.

The capstone also includes a small browser frontend. It shows streamed answer text, agent progress, citations, conversation thread reset, and a simulated approval interrupt. It is a teaching interface, not a production app. The browser frontend sends chat and approval requests to the local FastAPI server; its in-memory checkpointers reset when the server stops.

## How the lesson folders work

Each `module-XX-*` contains a module overview and three `chapter-XX-*` folders. Each chapter contains:

- `README.md`: purpose, plain-language teaching beats, a demo plan, practice, and a success check.
- `code/README.md`: the exact runnable source files or commands to use on camera.
- `diagrams/*.excalidraw`: an editable whiteboard for the concept.
- `diagrams/*.spec.json`: the diagram's caption, accessible description, and intended teaching point.

The integrated application lives in `src/travel_policy/`. Chapter demos point to that single source of truth instead of keeping 27 diverging copies of the same app.

## References

- [LangChain Python documentation](https://docs.langchain.com/oss/python/langchain/overview)
- [LangChain agents](https://docs.langchain.com/oss/python/langchain/agents)
- [LangChain retrieval and RAG](https://docs.langchain.com/oss/python/langchain/knowledge-base)
- [LangChain text splitters](https://docs.langchain.com/oss/python/langchain/chunking)
- [LangChain retrieval optimization](https://docs.langchain.com/oss/python/langchain/retrieval-optimization)
- [LangGraph persistence](https://docs.langchain.com/oss/python/langgraph/persistence)
- [LangChain RAG evaluation tutorial](https://docs.langchain.com/langsmith/evaluate-rag-tutorial)
- [uv documentation](https://docs.astral.sh/uv/)

Documentation and API references checked on 6 December 2026. Provider model names and hosted-service behavior can change; check provider documentation before recording or running paid calls.
