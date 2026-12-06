from __future__ import annotations

from langgraph.checkpoint.memory import InMemorySaver

from travel_policy.agent import build_agent


def conversation_demo() -> list[str]:
    checkpointer = InMemorySaver()
    agent = build_agent(checkpointer=checkpointer)
    config = {"configurable": {"thread_id": "course-demo-thread"}}
    outputs: list[str] = []

    for question in (
        "Can I take a train for an overnight trip?",
        "What should I keep as proof?",
    ):
        result = agent.invoke({"messages": [{"role": "user", "content": question}]}, config=config)
        outputs.append(str(result["messages"][-1].content))
    return outputs
