# Contributor instructions

## Teaching and writing

- Teach from first principles in simple technical English.
- Build one travel-policy assistant in chronological steps. Each chapter must use concepts already introduced.
- Explain what a concept is, why it is useful, how it works, one concrete example, a practice task, and an observable success check.
- Prefer concise explanations and purposeful visuals. Keep every Excalidraw board editable and include a caption and accessible description in its paired spec file.
- Do not use em dashes.
- Keep fictional policy data clearly fictional. Never add secrets or real customer data.

## Code changes

- Use Python 3.12, `pyproject.toml`, and `uv`.
- Pin compatible dependency ranges and update `uv.lock` when dependencies change.
- Verify LangChain and provider APIs against official documentation before teaching them.
- Keep examples small, runnable, and linked to the integrated capstone source under `src/travel_policy/`.
- Explain external API calls and possible provider charges before a lesson command that makes one.
- Do not enable hosted tracing by default. Explain that traces can contain prompts and outputs.
