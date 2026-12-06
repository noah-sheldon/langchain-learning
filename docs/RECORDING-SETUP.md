# Recording setup

1. Install Python 3.12 and `uv`, then run `uv sync --locked`.
2. Copy `.env.example` to `.env`. Add a provider key only for lessons that make model or embedding calls.
3. Run `uv run travel-policy --help` and `uv run travel-policy inspect-documents` before recording.
4. Start `uv run travel-policy-web` in a separate terminal and open `http://127.0.0.1:8000` for the streaming and approval lessons.
5. Keep `.env`, credentials, shell history, and unrelated personal tabs off screen.
6. Use the fictional sample policies. Provider calls may incur charges.
7. Open each `.excalidraw` file in Excalidraw or import it into the editor before recording.
8. Keep the one-take run-of-show and chapter marker CSV open. Pause between modules if needed, then record continuously or join the sections in editing.
