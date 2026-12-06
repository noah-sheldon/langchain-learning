# 1.3 · Set up a Python project

## Goal

Create a reproducible Python project with dependencies in pyproject.toml and secrets outside source control.

## Recording beats

**Open with:** A tutorial is hard to reproduce if every viewer installs an untracked set of packages.

1. **Explain the idea.** `pyproject.toml` declares the project and direct dependencies.
2. **Build the mental model.** `uv.lock` records the exact resolved package graph so the environment can be recreated.
3. **State the boundary.** A local `.env` file holds credentials and stays out of Git.
4. **Show it.** Show the repository root, `.env.example`, `pyproject.toml`, and `uv.lock`. Explain `uv sync --locked` and `uv run`.

## On-screen code

Project setup: `pyproject.toml`, `.env.example`, and `.gitignore`.

Run `uv sync --locked`, then `uv run travel-policy --help`. No provider key is needed for help.

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`set-up-a-python-project.excalidraw`](diagrams/set-up-a-python-project.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** uv turns declared dependencies into a repeatable environment and runs the app inside it.

**Accessible description:** A project setup flow from pyproject.toml through resolution and uv.lock to uv sync and uv run, with credentials loaded separately from a local environment file.

## Practice

Create a clean environment from the lockfile and run the CLI help command.

**Success check:** The help command runs after `uv sync --locked`; `.env` is ignored by Git.

## Close and transition

The project is ready. Next, make a model call through LangChain.

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `1.3 Set up a Python project`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
