# Code for 7.2: Stream messages and progress

`src/travel_policy/web.py` sends LangChain `messages` and `updates` events to the small browser UI in `frontend/`.

Run `uv run travel-policy-web`, open `http://127.0.0.1:8000`, and ask `Can I take a train for an overnight trip?`.

The integrated project under `src/travel_policy/` is the source of truth. Make edits there during the recording instead of maintaining a second copy in this chapter folder.
