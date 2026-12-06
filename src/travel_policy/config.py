from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[2]
POLICY_DIR = ROOT / "data" / "policies"


def load_settings() -> None:
    """Load local settings without printing or committing secret values."""
    load_dotenv(ROOT / ".env")


def required_api_key() -> str:
    load_settings()
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("Set OPENAI_API_KEY in .env before running a model-backed command.")
    return api_key


def model_name() -> str:
    load_settings()
    return os.getenv("OPENAI_MODEL", "gpt-4.1-mini")


def embedding_model_name() -> str:
    load_settings()
    return os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small")
