from __future__ import annotations

from langchain_openai import ChatOpenAI

from travel_policy.config import model_name, required_api_key


def chat_model(*, temperature: float = 0) -> ChatOpenAI:
    return ChatOpenAI(
        model=model_name(),
        temperature=temperature,
        api_key=required_api_key(),
    )
