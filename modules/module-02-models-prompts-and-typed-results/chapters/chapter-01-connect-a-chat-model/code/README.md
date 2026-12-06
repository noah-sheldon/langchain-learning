# Code for 2.1: Connect a chat model

`src/travel_policy/model.py` creates the provider model. `src/travel_policy/config.py` reads environment configuration.

With `.env` configured, run `uv run python -c 'from travel_policy.model import chat_model; print(chat_model().invoke("Say hello in five words.").content)'`.

The integrated project under `src/travel_policy/` is the source of truth. Make edits there during the recording instead of maintaining a second copy in this chapter folder.
