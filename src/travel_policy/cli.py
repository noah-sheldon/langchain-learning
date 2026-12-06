from __future__ import annotations

import argparse
import sys

from travel_policy.agent import ask_agent
from travel_policy.approval import run_approval_demo
from travel_policy.documents import load_policy_documents, split_policy_documents
from travel_policy.evaluation import evaluate_retrieval
from travel_policy.guardrails import demo_guardrail_paths
from travel_policy.rag import answer_with_rag
from travel_policy.retrieval import search_policy
from travel_policy.session import conversation_demo
from travel_policy.streaming import stream_agent_updates
from travel_policy.structured import classify_question


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="travel-policy", description="Course capstone assistant")
    subparsers = parser.add_subparsers(dest="command", required=True)
    for command in ("search", "rag", "agent", "classify", "stream"):
        subparser = subparsers.add_parser(command)
        subparser.add_argument("question", help="Question about the sample travel policies")
    subparsers.add_parser("evaluate", help="Check retrieval against the course question set")
    for command in ("inspect-documents", "inspect-chunks", "guardrail-demo", "conversation-demo", "approval-demo"):
        subparsers.add_parser(command)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "search":
            for index, doc in enumerate(search_policy(args.question), start=1):
                source_id = doc.metadata.get("source_id", "unknown")
                print(f"{index}. [{source_id}] {doc.page_content}\n")
            return 0
        if args.command == "rag":
            print(answer_with_rag(args.question))
            return 0
        if args.command == "agent":
            print(ask_agent(args.question))
            return 0
        if args.command == "classify":
            print(classify_question(args.question).model_dump_json(indent=2))
            return 0
        if args.command == "stream":
            for update in stream_agent_updates(args.question):
                print(update)
            return 0
        if args.command == "inspect-documents":
            for doc in load_policy_documents():
                print(f"{doc.metadata['source_id']} | {doc.metadata['title']} | {len(doc.page_content)} characters")
            return 0
        if args.command == "inspect-chunks":
            for index, doc in enumerate(split_policy_documents(), start=1):
                print(f"{index}. {doc.metadata['source_id']} @ {doc.metadata.get('start_index', 0)}: {doc.page_content[:180]!r}")
            return 0
        if args.command == "guardrail-demo":
            for outcome in demo_guardrail_paths():
                print(outcome)
            return 0
        if args.command == "conversation-demo":
            for message in conversation_demo():
                print(message)
            return 0
        if args.command == "approval-demo":
            decision = input("Approve the simulated claim submission? [y/N] ").strip().lower() == "y"
            print(run_approval_demo(approve=decision))
            return 0
        passed, total, results = evaluate_retrieval()
        for case, success, source_ids in results:
            status = "PASS" if success else "CHECK"
            print(f"{status} expected={case.expected_source_id} returned={source_ids}")
        print(f"Retrieval evidence: {passed}/{total} expected sources found in the top results.")
        return 0 if passed == total else 1
    except Exception as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
