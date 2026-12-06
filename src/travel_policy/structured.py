from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

from travel_policy.model import chat_model


class TravelQuestion(BaseModel):
    """A typed classification returned by the model."""

    category: Literal["rail", "hotel", "local_transport", "meal", "other"] = Field(
        description="The travel policy category needed to answer the question."
    )
    needs_policy_search: bool = Field(description="Whether policy evidence is needed.")
    reason: str = Field(description="A brief explanation for the classification.")


def classify_question(question: str) -> TravelQuestion:
    structured_model = chat_model().with_structured_output(TravelQuestion)
    return structured_model.invoke(
        [
            (
                "system",
                "Classify travel questions. Do not answer policy questions. "
                "Use other when no category fits.",
            ),
            ("human", question),
        ]
    )
