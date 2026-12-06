from __future__ import annotations

from travel_policy.agent import build_agent


def stream_agent_updates(question: str) -> list[str]:
    """Collect human-readable state updates without mixing them with final text."""
    agent = build_agent()
    events: list[str] = []
    for update in agent.stream(
        {"messages": [{"role": "user", "content": question}]},
        stream_mode="updates",
    ):
        for node_name, state_update in update.items():
            messages = state_update.get("messages", [])
            if messages:
                message = messages[-1]
                if getattr(message, "tool_calls", None):
                    for call in message.tool_calls:
                        events.append(f"Agent requested tool: {call['name']}")
                elif message.__class__.__name__ == "ToolMessage":
                    events.append(f"Tool returned evidence ({message.name})")
                elif getattr(message, "content", None):
                    events.append(f"{node_name}: {message.content}")
    return events
