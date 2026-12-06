# Review traces safely

Tracing is disabled by default. If you enable LangSmith, first use only the fictional sample policies and synthetic questions in this repository. Traces can contain prompts, user inputs, retrieved passages, tool arguments, and model outputs.

Set `LANGSMITH_TRACING=true` and the required LangSmith project and API key variables only in your local `.env`. Never commit credentials. Before recording, check the terminal and screen capture do not reveal keys. Do not send employer, customer, health, financial, or other confidential data to hosted tracing.

Use a trace to follow one request across model calls, tools, and retrieval. Ask: what input entered each step, what output came back, how long did it take, and where did the application decide to continue or stop? Redact or avoid sensitive fields before adopting tracing in a real system.
