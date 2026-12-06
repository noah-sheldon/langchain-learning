# Code for 8.2: Trace an agent run

`docs/TRACE-REVIEW.md` lists the steps and data boundaries; tracing is opt-in in `.env.example`.

Leave tracing off by default. If you explicitly enable it, run one synthetic policy query and inspect the model and tool spans.

The integrated project under `src/travel_policy/` is the source of truth. Make edits there during the recording instead of maintaining a second copy in this chapter folder.
