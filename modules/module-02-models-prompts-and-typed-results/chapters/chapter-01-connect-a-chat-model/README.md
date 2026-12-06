# 2.1 · Connect a chat model

## Goal

Configure a provider, send messages, and separate model settings from application logic.

## Recording beats

**Open with:** Start with one call. Do not hide provider behavior behind an agent before you can inspect the response.

1. **Explain the idea.** A chat model accepts messages and returns an assistant message.
2. **Build the mental model.** LangChain gives providers a common interface, while provider-specific settings still matter.
3. **State the boundary.** Keep model name and credentials in configuration, not scattered through application code.
4. **Show it.** Inspect `chat_model()` in `src/travel_policy/model.py`. Make one short invocation and inspect content and usage metadata without printing secrets.

## On-screen code

`src/travel_policy/model.py` creates the provider model. `src/travel_policy/config.py` reads environment configuration.

With `.env` configured, run `uv run python -c 'from travel_policy.model import chat_model; print(chat_model().invoke("Say hello in five words.").content)'`.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`connect-a-chat-model.excalidraw`](diagrams/connect-a-chat-model.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** The application calls a common model interface; the configured provider returns a message.

**Accessible description:** A request and response flow between the application, LangChain model interface, and model provider.

## Practice

Run one small call and explain where the provider, model name, and API key are configured.

**Success check:** The call returns a response, and the key is not printed or committed.

## Close and transition

A model call needs a context contract. Next, separate instructions from request data.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `2.1 Connect a chat model`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
