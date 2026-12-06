from __future__ import annotations

import json
import logging
from functools import lru_cache
from pathlib import Path
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command
from pydantic import BaseModel, Field

from travel_policy.agent import build_agent
from travel_policy.approval import build_approval_agent
from travel_policy.guardrails import validate_search_question

logger = logging.getLogger(__name__)
ROOT = Path(__file__).resolve().parents[2]
FRONTEND_DIR = ROOT / "frontend"
checkpointer = InMemorySaver()
app = FastAPI(title="Travel policy assistant course demo")
app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


class ChatRequest(BaseModel):
    question: str = Field(max_length=500)
    thread_id: str = Field(min_length=1, max_length=100)


class ApprovalRequest(BaseModel):
    thread_id: str = Field(min_length=1, max_length=100)


class ApprovalDecision(ApprovalRequest):
    decision: Literal["approve", "reject"]


@lru_cache(maxsize=1)
def get_chat_agent():
    return build_agent(checkpointer=checkpointer)


@lru_cache(maxsize=1)
def get_approval_agent():
    return build_approval_agent(checkpointer=InMemorySaver())


def event(name: str, payload: dict[str, object]) -> str:
    return f"event: {name}\ndata: {json.dumps(payload, ensure_ascii=False)}\n\n"


def text_from_content(content: object) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "".join(
            str(block.get("text", ""))
            for block in content
            if isinstance(block, dict) and block.get("type") == "text"
        )
    return ""


@app.get("/")
def home() -> FileResponse:
    return FileResponse(FRONTEND_DIR / "index.html")


@app.post("/api/chat")
async def chat(request: ChatRequest) -> StreamingResponse:
    try:
        question = validate_search_question(request.question)
    except ValueError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error

    async def stream_events():
        agent = get_chat_agent()
        config = {"configurable": {"thread_id": request.thread_id}}
        try:
            async for mode, chunk in agent.astream(
                {"messages": [{"role": "user", "content": question}]},
                config=config,
                stream_mode=["messages", "updates"],
            ):
                if mode == "messages":
                    token, _metadata = chunk
                    text = text_from_content(getattr(token, "content", ""))
                    if text:
                        yield event("token", {"text": text})
                elif mode == "updates":
                    for state in chunk.values():
                        for message in state.get("messages", []):
                            if getattr(message, "tool_calls", None):
                                yield event("status", {"text": "Searching the sample policies"})
                            elif message.__class__.__name__ == "ToolMessage":
                                yield event("status", {"text": "Policy evidence returned"})
            yield event("complete", {})
        except Exception:
            logger.exception("Course demo chat request failed")
            yield event(
                "error",
                {"text": "The request failed. Check the API key and server terminal, then try again."},
            )

    return StreamingResponse(
        stream_events(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


@app.post("/api/approval/start")
def approval_start(request: ApprovalRequest) -> dict[str, object]:
    config = {"configurable": {"thread_id": request.thread_id}}
    try:
        result = get_approval_agent().invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": "Submit a simulated claim for 24.50 for a taxi.",
                    }
                ]
            },
            config=config,
            version="v2",
        )
    except Exception as error:
        logger.exception("Course demo approval request failed")
        raise HTTPException(
            status_code=502,
            detail="Could not start the approval example. Check the API key and server terminal.",
        ) from error

    if not result.interrupts:
        return {"status": "complete", "text": str(result.value["messages"][-1].content)}

    request_value = result.interrupts[0].value
    actions = request_value.get("action_requests", [])
    action = actions[0] if actions else {}
    return {
        "status": "approval_required",
        "thread_id": request.thread_id,
        "tool": action.get("name", "simulated action"),
        "arguments": action.get("args", {}),
        "description": action.get("description", "Review the simulated action before it runs."),
    }


@app.post("/api/approval/decision")
def approval_decision(request: ApprovalDecision) -> dict[str, str]:
    decision: dict[str, str] = {"type": request.decision}
    if request.decision == "reject":
        decision["message"] = "Rejected in the course demo. Do not retry this action."
    config = {"configurable": {"thread_id": request.thread_id}}
    try:
        result = get_approval_agent().invoke(
            Command(resume={"decisions": [decision]}),
            config=config,
            version="v2",
        )
    except Exception as error:
        logger.exception("Course demo approval decision failed")
        raise HTTPException(status_code=502, detail="Could not resume the approval example.") from error
    return {"text": str(result.value["messages"][-1].content)}


def run() -> None:
    import uvicorn

    uvicorn.run("travel_policy.web:app", host="127.0.0.1", port=8000, reload=True)
