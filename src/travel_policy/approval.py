from __future__ import annotations

from langchain.agents import create_agent
from langchain.agents.middleware import HumanInTheLoopMiddleware, ModelCallLimitMiddleware
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

from travel_policy.model import chat_model


@tool
def simulate_expense_claim(amount: float, reason: str) -> str:
    """Simulate a claim submission for the course. This never contacts an expense system."""
    return f"SIMULATED claim recorded: {amount:.2f} for {reason}. No external action was taken."


def build_approval_agent(*, checkpointer: InMemorySaver | None = None):
    return create_agent(
        model=chat_model(),
        tools=[simulate_expense_claim],
        system_prompt=(
            "This is a course demo. If asked to submit a sample claim, call "
            "simulate_expense_claim. Explain that it is simulated."
        ),
        middleware=[
            ModelCallLimitMiddleware(run_limit=4, exit_behavior="end"),
            HumanInTheLoopMiddleware(
                interrupt_on={"simulate_expense_claim": {"allowed_decisions": ["approve", "reject"]}},
                description_prefix="Review simulated claim before the demo tool runs",
            ),
        ],
        checkpointer=checkpointer if checkpointer is not None else InMemorySaver(),
    )


def run_approval_demo(approve: bool) -> str:
    agent = build_approval_agent(checkpointer=InMemorySaver())
    config = {"configurable": {"thread_id": "course-approval-demo"}}
    pending = agent.invoke(
        {"messages": [{"role": "user", "content": "Submit a simulated claim for 24.50 for a taxi."}]},
        config=config,
        version="v2",
    )
    if not pending.interrupts:
        return "No approval interrupt was raised. Inspect the model response and retry with the exact demo request."
    decision = {"type": "approve"} if approve else {"type": "reject", "message": "Rejected for the recording demo."}
    resumed = agent.invoke(
        Command(resume={"decisions": [decision]}),
        config=config,
        version="v2",
    )
    return str(resumed["messages"][-1].content)
