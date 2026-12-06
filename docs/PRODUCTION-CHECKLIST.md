# Production gaps to resolve

This course app is deliberately local and small. Before adapting it to real users, design and review:

- Authentication, authorization, tenant boundaries, and secrets management.
- Approved data sources, retention, deletion, encryption, and privacy review.
- Persistent vector storage, document update/deletion flows, and retrieval quality checks.
- Timeouts, retries with backoff, rate limits, budgets, and idempotency.
- Durable checkpoints and recovery for long-running work.
- Human approval policies for consequential actions, with audit records.
- Versioned evaluations, monitoring, incident response, and rollback.
- Accessibility, user-facing progress, useful errors, and clear limits.
- Provider terms, model availability, cost controls, and regional requirements.

Do not treat an in-memory checkpointer, a small sample evaluation set, or a model-generated answer as production readiness.
