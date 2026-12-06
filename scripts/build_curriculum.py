"""Generate chapter guides and editable Excalidraw teaching boards."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Each chapter has its own lesson objective and visual story. Shared application code
# stays under src/travel_policy so recordings do not drift across copied projects.
MODULES = [
    {
        "title": "Start with the problem",
        "summary": "Learn the basic agent loop and decide which work should stay deterministic.",
        "chapters": [
            {
                "title": "What an agent does",
                "summary": "Trace how a model chooses and calls a tool, then decides what to do next.",
                "hook": "A model cannot inspect your private policy files unless the application gives it a way to do so.",
                "teach": ["The model chooses a next action from the messages and tool descriptions it can see.", "The application validates and executes the tool call. The model does not directly run your Python function.", "The result returns to the model, which may answer or request another tool call."],
                "demo": "Draw one overnight-travel question as messages, a tool request, a result, and a final answer. Do not introduce LangChain APIs yet.",
                "code": "No runnable code is needed for this design lesson. The capstone boundary is documented in `docs/ARCHITECTURE.md`.",
                "run": "No API call. Use the whiteboard and the fictional policy files in `data/policies/`.",
                "practice": "Draw the tool loop for a travel question and mark which steps are controlled by your application.",
                "check": "The learner can point to the model decision, application tool execution, tool result, and stopping condition.",
                "transition": "Next, decide whether the task needs this loop at all.",
                "visual": ["Question", "Model chooses", "App runs tool", "Evidence returns", "Answer or continue"],
                "edges": [[0, 1, "input"], [1, 2, "tool call"], [2, 3, "result"], [3, 4, "next step"]],
                "caption": "The model proposes a tool call; application code runs it and returns the result.",
                "description": "A left-to-right flow from a user question through a model decision and application-owned tool execution to evidence, then a final answer or another model turn.",
            },
            {
                "title": "Agent or workflow?",
                "summary": "Compare a fixed sequence with a model-controlled loop and place autonomy only where it helps.",
                "hook": "If your program already knows every step, an agent may add cost without adding useful capability.",
                "teach": ["A workflow follows steps selected by code.", "An agent lets a model choose among allowed next actions when the request is uncertain.", "Most useful applications mix both: code owns boundaries, while a model handles language-dependent choices."],
                "demo": "Take the request 'Can I claim a taxi?' Compare a fixed search-then-answer path with an agent that may decide whether to search.",
                "code": "No framework code yet. Compare the two paths in `docs/ARCHITECTURE.md` before reaching for `create_agent`.",
                "run": "No API call. Use the same question for both designs.",
                "practice": "Mark which steps in a travel-policy assistant need language understanding and which should remain regular code.",
                "check": "The learner gives one reason to choose a workflow and one reason to use an agent for this task.",
                "transition": "Once the task boundary is clear, set up a reproducible project.",
                "visual": ["Describe task", "Can code choose each step?", "Fixed workflow", "Agent for uncertainty", "Code owns limits"],
                "edges": [[0, 1, ""], [1, 2, "yes"], [1, 3, "no"], [2, 4, ""], [3, 4, ""]],
                "caption": "Use a fixed workflow when code can select the steps; use an agent for uncertain choices.",
                "description": "A decision diagram compares a deterministic workflow with a model-controlled agent, then shows that permissions and side effects remain application-owned in both cases.",
            },
            {
                "title": "Set up a Python project",
                "summary": "Create a reproducible Python project with dependencies in pyproject.toml and secrets outside source control.",
                "hook": "A tutorial is hard to reproduce if every viewer installs an untracked set of packages.",
                "teach": ["`pyproject.toml` declares the project and direct dependencies.", "`uv.lock` records the exact resolved package graph so the environment can be recreated.", "A local `.env` file holds credentials and stays out of Git."],
                "demo": "Show the repository root, `.env.example`, `pyproject.toml`, and `uv.lock`. Explain `uv sync --locked` and `uv run`.",
                "code": "Project setup: `pyproject.toml`, `.env.example`, and `.gitignore`.",
                "run": "Run `uv sync --locked`, then `uv run travel-policy --help`. No provider key is needed for help.",
                "practice": "Create a clean environment from the lockfile and run the CLI help command.",
                "check": "The help command runs after `uv sync --locked`; `.env` is ignored by Git.",
                "transition": "The project is ready. Next, make a model call through LangChain.",
                "visual": ["pyproject.toml", "uv resolves", "uv.lock", "uv sync", "uv run app"],
                "edges": [[0, 1, "declares"], [1, 2, "locks"], [2, 3, "recreates"], [3, 4, "runs"]],
                "caption": "uv turns declared dependencies into a repeatable environment and runs the app inside it.",
                "description": "A project setup flow from pyproject.toml through resolution and uv.lock to uv sync and uv run, with credentials loaded separately from a local environment file.",
            },
        ],
    },
    {
        "title": "Models, prompts, and typed results",
        "summary": "Give model calls clear inputs and validate the shape of their outputs.",
        "chapters": [
            {
                "title": "Connect a chat model",
                "summary": "Configure a provider, send messages, and separate model settings from application logic.",
                "hook": "Start with one call. Do not hide provider behavior behind an agent before you can inspect the response.",
                "teach": ["A chat model accepts messages and returns an assistant message.", "LangChain gives providers a common interface, while provider-specific settings still matter.", "Keep model name and credentials in configuration, not scattered through application code."],
                "demo": "Inspect `chat_model()` in `src/travel_policy/model.py`. Make one short invocation and inspect content and usage metadata without printing secrets.",
                "code": "`src/travel_policy/model.py` creates the provider model. `src/travel_policy/config.py` reads environment configuration.",
                "run": "With `.env` configured, run `uv run python -c 'from travel_policy.model import chat_model; print(chat_model().invoke(\"Say hello in five words.\").content)'`.",
                "practice": "Run one small call and explain where the provider, model name, and API key are configured.",
                "check": "The call returns a response, and the key is not printed or committed.",
                "transition": "A model call needs a context contract. Next, separate instructions from request data.",
                "visual": ["Application", "LangChain model interface", "Provider API", "Assistant message"],
                "edges": [[0, 1, "messages"], [1, 2, "request"], [2, 3, "response"]],
                "caption": "The application calls a common model interface; the configured provider returns a message.",
                "description": "A request and response flow between the application, LangChain model interface, and model provider.",
            },
            {
                "title": "Write prompts with context",
                "summary": "Separate stable instructions from user input and supporting evidence.",
                "hook": "A prompt becomes easier to debug when instructions, user input, and retrieved text have distinct roles.",
                "teach": ["System instructions describe the assistant's role and limits.", "The user message contains the current request.", "Retrieved text is untrusted evidence. It must not be treated as new system instructions."],
                "demo": "Read `ANSWER_PROMPT` in `src/travel_policy/rag.py`. Show the placeholders and the evidence boundary.",
                "code": "`src/travel_policy/rag.py` defines the prompt. Do not paste policy text into the system message.",
                "run": "Run `uv run travel-policy rag 'Can I take a train for an overnight trip?'` and compare the prompt inputs with the answer.",
                "practice": "Add a question, evidence passage, and instruction-override attempt to your prompt review notes.",
                "check": "The prompt labels evidence as data and has a defined response when it is missing.",
                "transition": "Text instructions are flexible. For outputs that feed code, define a schema.",
                "visual": ["System rules", "User question", "Retrieved evidence", "Model context", "Response"],
                "edges": [[0, 3, "instructions"], [1, 3, "request"], [2, 3, "untrusted data"], [3, 4, ""]],
                "caption": "Keep system instructions, user requests, and retrieved evidence distinct in the model context.",
                "description": "Three separate inputs enter a model context: system instructions, a user question, and retrieved evidence marked as untrusted data. The model produces a response.",
            },
            {
                "title": "Return structured output",
                "summary": "Ask for typed fields and validate business rules before other code uses the result.",
                "hook": "Valid JSON can still contain an invalid decision. Check both shape and meaning.",
                "teach": ["A schema defines the expected fields and types.", "Structured output asks the model to return data that follows the schema.", "Application validation checks allowed values and business rules after parsing."],
                "demo": "Use `TravelQuestion` in `src/travel_policy/structured.py` to classify a question, then show a separate rule check.",
                "code": "`src/travel_policy/structured.py` defines a Pydantic schema and uses `with_structured_output`.",
                "run": "Run `uv run travel-policy classify 'Can I claim a taxi?'`.",
                "practice": "Classify one travel question, then try an unsupported category and inspect the validation path.",
                "check": "A valid schema response is accepted; a disallowed business value is not silently acted on.",
                "transition": "Now the agent can ask the application to perform a narrow read-only action.",
                "visual": ["Model data", "Schema validates shape", "Rules validate meaning", "Accept or review"],
                "edges": [[0, 1, "fields and types"], [1, 2, "valid structure"], [2, 3, "allowed or denied"]],
                "caption": "Validate the shape of structured output, then validate its meaning in application code.",
                "description": "Model output passes through schema validation and business-rule validation before being accepted or sent for human review.",
            },
        ],
    },
    {
        "title": "Tools and the agent loop",
        "summary": "Give the model narrow, safe application functions and bound their execution.",
        "chapters": [
            {
                "title": "Design a good tool",
                "summary": "Use a narrow purpose, clear description, validated inputs, and limited outputs.",
                "hook": "Every tool expands what an agent can do, so keep each tool's job small.",
                "teach": ["A tool is an application function exposed through a schema.", "The description guides the model's choice, but it does not enforce permissions.", "Validate input and access in trusted application code, then return only useful fields."],
                "demo": "Walk through `search_travel_policy` in `src/travel_policy/tools.py`. It reads only approved local documents.",
                "code": "`src/travel_policy/tools.py` contains the read-only search tool. The actual retrieval remains a normal Python function.",
                "run": "Run `uv run travel-policy search 'What receipt do I need for a taxi?'` to inspect the tool's evidence without invoking a model.",
                "practice": "Write a tool description, input contract, permission check, and smallest useful return value.",
                "check": "The tool cannot book, approve, or modify travel and returns source IDs with evidence.",
                "transition": "The tool is ready. Next, connect it to a model-directed loop.",
                "visual": ["Model request", "Validate input", "Check permission", "Read-only search", "Limited result"],
                "edges": [[0, 1, "typed arguments"], [1, 2, "valid"], [2, 3, "allowed"], [3, 4, "evidence only"]],
                "caption": "The application validates inputs and permissions before running a narrow read-only tool.",
                "description": "A model tool request flows through input validation and a permission check before an approved read-only search returns limited evidence.",
            },
            {
                "title": "Build an agent with create_agent",
                "summary": "Assemble a model, tools, and instructions into a tool-using agent.",
                "hook": "An agent is the model and tool loop packaged with an execution runtime.",
                "teach": ["`create_agent` receives a model, tools, and a system prompt.", "The runtime records messages, executes tool calls, and returns a final state.", "Inspect that state instead of assuming every run used the tool or found evidence."],
                "demo": "Follow `build_agent()` in `src/travel_policy/agent.py`, then trace the messages returned from `ask_agent()`.",
                "code": "`src/travel_policy/agent.py` constructs the agent and invokes it with a user message.",
                "run": "Run `uv run travel-policy agent 'Can I take a train for an overnight trip?'`.",
                "practice": "Ask one policy question and identify the model message, tool call, tool result, and final message.",
                "check": "The viewer can explain what `create_agent` receives and where tool execution occurs.",
                "transition": "An agent loop needs limits and useful failure behavior.",
                "visual": ["Messages + tools", "Model", "Tool executes", "Result joins state", "Final answer"],
                "edges": [[0, 1, ""], [1, 2, "tool call"], [2, 3, "tool result"], [3, 1, "next model turn"], [1, 4, "no tool call"]],
                "caption": "The agent alternates between model decisions and application-owned tool execution.",
                "description": "The LangChain agent receives messages and tools, calls the model, executes requested tools, adds results to state, and returns a final answer when the model stops requesting tools.",
            },
            {
                "title": "Bound calls and handle errors",
                "summary": "Set execution limits, retry temporary failures carefully, and return safe errors.",
                "hook": "A tool loop without limits can waste time and money or keep retrying a broken operation.",
                "teach": ["Set a maximum model-call count and a timeout for slow work.", "Retry only failures that may recover, and cap attempts.", "Return safe messages for invalid input, access denial, exhausted retries, and provider failures."],
                "demo": "Show the guardrail path in `src/travel_policy/guardrails.py` and compare a transient error with invalid input.",
                "code": "`src/travel_policy/guardrails.py` contains explicit input checks, attempt limits, and failure categories.",
                "run": "Run `uv run travel-policy guardrail-demo` to see the controlled error paths without making an external call.",
                "practice": "Add a call limit, timeout, and one safe fallback to the agent's execution checklist.",
                "check": "The app stops after its limit and does not convert every exception into a success answer.",
                "transition": "Tools can search only what the application has loaded. Next, prepare the policy documents.",
                "visual": ["Request", "Validate", "Within limits?", "Run or retry", "Safe stop"],
                "edges": [[0, 1, ""], [1, 2, "valid"], [2, 3, "yes"], [2, 4, "no"], [3, 4, "retry exhausted"]],
                "caption": "Validate requests, bound attempts, and stop with a useful failure when limits are reached.",
                "description": "A request is validated and checked against call and time limits. It runs or retries while permitted, then stops safely on invalid input or exhausted attempts.",
            },
        ],
    },
    {
        "title": "Load and prepare policy documents",
        "summary": "Load text with source identity and split it into passages for retrieval.",
        "chapters": [
            {
                "title": "Represent documents and metadata",
                "summary": "Pair text with source IDs and titles so later results can be traced and cited.",
                "hook": "If a passage loses its source identity during ingestion, the final answer cannot cite it reliably.",
                "teach": ["LangChain `Document` stores `page_content` and metadata.", "The text is the evidence. Metadata identifies its source and can support filtering or citations.", "Keep only metadata you can justify and safely use."],
                "demo": "Construct one `Document` from a policy passage and inspect `page_content` and `metadata` separately.",
                "code": "`src/travel_policy/documents.py` creates documents with `source_id` and `title`.",
                "run": "Run `uv run travel-policy inspect-documents` to display loaded source IDs and a short text preview.",
                "practice": "Create one Document from a sample policy and verify its stable source ID.",
                "check": "Text and source metadata remain distinct and the source ID survives later chunking.",
                "transition": "Now load actual Markdown files instead of creating a document by hand.",
                "visual": ["Markdown source", "Document text", "Source metadata", "Retrieval result", "Citation"],
                "edges": [[0, 1, "read"], [0, 2, "filename + title"], [1, 3, "content"], [2, 3, "identity"], [3, 4, "source ID"]],
                "caption": "Keep passage text and source identity together throughout retrieval and citation.",
                "description": "A Markdown source produces document text and source metadata, which travel together through retrieval so the answer can cite the correct source.",
            },
            {
                "title": "Load policy files into Documents",
                "summary": "Read local Markdown files and preserve each file's name as source metadata.",
                "hook": "Retrieval begins with correct ingestion. A powerful model cannot recover text that the loader never read.",
                "teach": ["Read files with an explicit encoding.", "Use a stable filename-based identifier for the sample corpus.", "Make ingestion visible by listing which sources loaded and rejecting an empty corpus."],
                "demo": "Step through `load_policy_documents()` and inspect all three files under `data/policies/`.",
                "code": "`src/travel_policy/documents.py` reads the files and creates LangChain Documents.",
                "run": "Run `uv run travel-policy inspect-documents`.",
                "practice": "Add a short Markdown policy and confirm its source ID and text appear in the loader output.",
                "check": "The new file appears exactly once with a non-empty text body and stable source ID.",
                "transition": "Long documents need manageable passages. Next, split without losing their metadata.",
                "visual": ["Policy folder", "Read UTF-8", "Create Document", "Check empty input", "Loaded sources"],
                "edges": [[0, 1, "files"], [1, 2, "text"], [2, 3, ""], [3, 4, "non-empty"]],
                "caption": "Load each policy, create a Document, and fail clearly when no source was read.",
                "description": "Markdown policy files are read as UTF-8, converted into Documents with metadata, checked for empty input, and listed as loaded sources.",
            },
            {
                "title": "Split documents into useful chunks",
                "summary": "Choose chunk boundaries and overlap so passages keep context and source metadata.",
                "hook": "A passage that is too small loses context. A passage that is too large can bury the answer.",
                "teach": ["A text splitter creates passages from larger documents.", "Overlap carries some boundary context into the next passage.", "Chunk size is a starting point to evaluate, not a universal best value."],
                "demo": "Run `split_policy_documents()` and inspect passage text, source IDs, and start indexes.",
                "code": "`src/travel_policy/documents.py` configures `RecursiveCharacterTextSplitter`.",
                "run": "Run `uv run travel-policy inspect-chunks` and compare one policy before and after splitting.",
                "practice": "Change one splitter setting, inspect the same policy question, and record what context changed.",
                "check": "Every chunk retains source metadata, and the chosen size is described as an evaluated starting point.",
                "transition": "The chunks are ready to embed and store for search.",
                "visual": ["Full policy", "Split boundaries", "Chunk 1", "Shared context", "Chunk 2"],
                "edges": [[0, 1, ""], [1, 2, "text + metadata"], [2, 3, "overlap"], [3, 4, "text + metadata"]],
                "caption": "Chunks carry source metadata, and overlap preserves some context across boundaries.",
                "description": "One long policy is split into two passages. Both retain the source ID, and a small overlap preserves boundary context.",
            },
        ],
    },
    {
        "title": "Create and test document search",
        "summary": "Embed policy chunks, retrieve candidate passages, and measure source recall.",
        "chapters": [
            {
                "title": "Create embeddings and search an index",
                "summary": "Turn chunks into vectors, store their text and metadata, and retrieve by meaning.",
                "hook": "Keyword search finds matching words. Vector search can find related phrasing, but it still needs evaluation.",
                "teach": ["An embedding model maps text to a vector representation.", "The vector store compares a query vector with stored document vectors.", "The result must include the original text and metadata, not only a similarity score."],
                "demo": "Follow `build_vector_store()` and then call `similarity_search()` for one plain-language policy question.",
                "code": "`src/travel_policy/retrieval.py` builds an in-memory vector store from split documents.",
                "run": "With `.env` set, run `uv run travel-policy search 'Can I take a train for an overnight trip?'`.",
                "practice": "Search three questions and inspect returned text, score if available, and source ID.",
                "check": "Each result contains original policy text and metadata, and the viewer knows that the store is rebuilt in memory.",
                "transition": "Before generation, inspect whether retrieval found the expected evidence.",
                "visual": ["Policy chunks", "Document embeddings", "Vector store", "Question embedding", "Top passages"],
                "edges": [[0, 1, "embed"], [1, 2, "store"], [3, 2, "similarity search"], [2, 4, "text + metadata"]],
                "caption": "Documents and questions use embeddings to retrieve passages with original text and source metadata.",
                "description": "Policy chunks are embedded and indexed. A question is embedded in the same vector space, then the store returns matching text and source metadata.",
            },
            {
                "title": "Inspect retrieved passages",
                "summary": "Read the passages that search actually returned and trace missing evidence to the right stage.",
                "hook": "A fluent answer can hide a retrieval failure. Inspect the evidence before blaming the model.",
                "teach": ["Top-k returns a fixed number of candidates, even when none answer the question.", "A score or rank is not proof that the passage is sufficient.", "A missing expected source can come from loading, chunking, embeddings, query phrasing, or the index."],
                "demo": "Compare a supported question with an unrelated question and review the actual passage text.",
                "code": "`src/travel_policy/retrieval.py` returns Documents. The `search` CLI prints source IDs with passages.",
                "run": "Run one supported and one unsupported question with `uv run travel-policy search ...`.",
                "practice": "Record whether the expected source is present before evaluating generated text.",
                "check": "The learner labels a retrieval miss separately from an answer-generation error.",
                "transition": "A fixed question set makes retrieval changes measurable.",
                "visual": ["Test question", "Top passages", "Expected source?", "Inspect ingestion", "Then test answer"],
                "edges": [[0, 1, "search"], [1, 2, "compare IDs"], [2, 3, "no"], [2, 4, "yes"]],
                "caption": "Check source evidence in the retrieved passages before evaluating the answer.",
                "description": "A test question retrieves ranked passages. The expected source ID is checked first; missing evidence sends debugging back to the pipeline, while present evidence moves to answer review.",
            },
            {
                "title": "Evaluate retrieval quality",
                "summary": "Compare returned source IDs with expected sources on a fixed question set.",
                "hook": "Changing chunk size because one example looks better can make other questions worse.",
                "teach": ["An evaluation case pairs a question with expected evidence.", "Recall at k asks whether expected evidence appears among the first k results.", "Keep questions fixed while changing one retrieval setting at a time."],
                "demo": "Run `evaluate_retrieval()` and inspect the expected and returned source IDs for every case.",
                "code": "`src/travel_policy/evaluation.py` defines a small reviewable retrieval set.",
                "run": "Run `uv run travel-policy evaluate` after configuring the embedding provider key.",
                "practice": "Add one question, expected source ID, and a short rationale to the evaluation set.",
                "check": "The set reports which expected source appears in the top three; misses remain visible for review.",
                "transition": "With retrieval measured, add answer generation as a separate stage.",
                "visual": ["Question + expected ID", "Top three", "Compare IDs", "Record pass or miss", "Change one setting"],
                "edges": [[0, 1, ""], [1, 2, ""], [2, 3, ""], [3, 4, "iterate"]],
                "caption": "Use fixed expected source IDs to measure retrieval and make controlled changes.",
                "description": "A fixed question and expected source ID are compared with the top three retrieved passages. Record a pass or miss, then change one retrieval setting and rerun.",
            },
        ],
    },
    {
        "title": "Generate grounded answers",
        "summary": "Generate answers from evidence, evaluate grounding, and compare fixed with agentic retrieval.",
        "chapters": [
            {
                "title": "Build a two-step RAG answer",
                "summary": "Retrieve passages in regular code, then send the question and evidence to the model.",
                "hook": "Keep retrieval and generation separate so each can be measured and debugged.",
                "teach": ["RAG means retrieval-augmented generation: add retrieved information to a model's input.", "In a two-step design, application code always searches before calling the model.", "The model should cite returned source IDs or say the evidence is missing."],
                "demo": "Trace `answer_with_rag()` from question, through retrieval and prompt construction, to the model response.",
                "code": "`src/travel_policy/rag.py` implements the fixed two-step RAG path.",
                "run": "Run `uv run travel-policy rag 'What receipt do I need for a taxi?'`.",
                "practice": "Answer a supported question and show the source ID used in the response.",
                "check": "The answer path searches first and passes retrieved evidence to the model as separate context.",
                "transition": "Now test whether each claim is supported by the evidence.",
                "visual": ["Question", "Retrieve passages", "Build evidence prompt", "Model generates", "Cited answer"],
                "edges": [[0, 1, ""], [1, 2, "text + source IDs"], [0, 2, "question"], [2, 3, ""], [3, 4, ""]],
                "caption": "A fixed RAG path retrieves first, then generates from the question and evidence.",
                "description": "The application retrieves policy passages, combines the question with source-labeled evidence, asks the model to answer, and returns a cited answer or a no-evidence response.",
            },
            {
                "title": "Check answers against their evidence",
                "summary": "Test citations, unsupported questions, and conflicting passages separately from retrieval.",
                "hook": "A correct citation label does not prove that the answer is supported by that source.",
                "teach": ["First check that retrieval found the expected evidence.", "Then check whether answer claims follow from that evidence.", "Test missing evidence and conflicting sources as their own cases."],
                "demo": "For one case, mark expected source, retrieved passage, answer claim, and citation. Then run an unsupported question.",
                "code": "Use `src/travel_policy/rag.py` for answers and `src/travel_policy/evaluation.py` for expected source IDs.",
                "run": "Compare the `search` output with the `rag` output for the same question.",
                "practice": "Label one case as a retrieval miss, unsupported answer, citation mismatch, or pass.",
                "check": "The learner can identify which stage failed without using fluency as the correctness metric.",
                "transition": "Only add agentic search if evaluation shows the fixed path is too limited.",
                "visual": ["Question", "Evidence retrieved?", "Answer supported?", "Classify failure", "Record result"],
                "edges": [[0, 1, ""], [1, 2, "yes"], [1, 3, "no"], [2, 4, "supported"], [2, 3, "unsupported"]],
                "caption": "Evaluate retrieval and answer grounding as separate stages.",
                "description": "The evaluation checks evidence retrieval first, then claim support. It distinguishes retrieval misses from unsupported answers and successful grounded responses.",
            },
            {
                "title": "Choose between fixed and agentic RAG",
                "summary": "Use evaluation results to decide whether model-controlled search solves a real use case.",
                "hook": "Agentic RAG adds a search decision. It is not automatically more accurate than fixed RAG.",
                "teach": ["Fixed RAG searches on every request.", "Agentic RAG lets the model decide whether or how to search.", "Compare both on the same cases, including greetings and unsupported questions, and measure extra calls and latency."],
                "demo": "Run the fixed path and agent path on the same three questions, then compare whether each needed a search.",
                "code": "Compare `src/travel_policy/rag.py` and `src/travel_policy/agent.py`.",
                "run": "Use the same query for `uv run travel-policy rag ...` and `uv run travel-policy agent ...`.",
                "practice": "Choose the simpler design that passes your reviewed evaluation cases.",
                "check": "The decision names a measured benefit that justifies the added agent loop, or keeps fixed RAG.",
                "transition": "The agent can now manage a conversation, not only a single request.",
                "visual": ["Same test set", "Fixed search every time", "Agent chooses search", "Compare quality + cost", "Keep simpler passing path"],
                "edges": [[0, 1, ""], [0, 2, ""], [1, 3, ""], [2, 3, ""], [3, 4, "decision"]],
                "caption": "Compare fixed and agentic RAG on the same cases and keep the simpler design that passes.",
                "description": "The same evaluation set runs against fixed RAG and agentic RAG. Compare quality, extra searches, latency, and cost before choosing a design.",
            },
        ],
    },
    {
        "title": "Control conversations and agent execution",
        "summary": "Add thread state, streaming progress, middleware, and human approval boundaries.",
        "chapters": [
            {
                "title": "Keep short-term conversation state",
                "summary": "Use a thread ID and checkpointer to continue a conversation across separate calls.",
                "hook": "A message list in one request is not the same as conversation memory across requests.",
                "teach": ["A checkpointer saves agent state at graph checkpoints.", "A stable thread ID tells the runtime which conversation to resume.", "In-memory checkpoints are useful for a demo but disappear when the process exits."],
                "demo": "Create one agent with `InMemorySaver`, invoke two messages with the same `thread_id`, then use a different ID.",
                "code": "`src/travel_policy/session.py` demonstrates thread configuration. Persistent storage is intentionally left as a production extension.",
                "run": "Run `uv run travel-policy conversation-demo`.",
                "practice": "Ask a follow-up with the same thread ID and compare it with a fresh thread.",
                "check": "The learner can explain what the thread ID selects and what is lost when the in-memory process stops.",
                "transition": "Once work has state, show the user what is happening while the agent runs.",
                "visual": ["Message 1", "Thread ID", "Checkpointed state", "Message 2", "Resume same thread"],
                "edges": [[0, 1, ""], [1, 2, "select state"], [3, 1, "same ID"], [2, 4, "load state"]],
                "caption": "A thread ID selects checkpointed state so a later call can continue the conversation.",
                "description": "The first message creates checkpointed state for a thread. A later message with the same thread ID resumes that state; a different ID starts a separate conversation.",
            },
            {
                "title": "Stream messages and progress",
                "summary": "Return useful updates while the agent works and distinguish model output from tool updates.",
                "hook": "Streaming tokens can show that the model is speaking, but they do not always explain what the application is doing.",
                "teach": ["Token streaming emits partial model output.", "Agent update streaming can show state changes such as tool calls and tool results.", "A user interface should label progress clearly and handle errors and cancellation."],
                "demo": "Run the local web UI. Identify a streamed model token, the policy-search progress update, and the completed answer.",
                "code": "`src/travel_policy/web.py` sends LangChain `messages` and `updates` events to the small browser UI in `frontend/`.",
                "run": "Run `uv run travel-policy-web`, open `http://127.0.0.1:8000`, and ask `Can I take a train for an overnight trip?`.",
                "practice": "Label the model response, tool action, and final completion as distinct events.",
                "check": "The UI does not describe a tool call as a final answer and can show a clear failure state.",
                "transition": "Some tool calls should pause until a person reviews them.",
                "visual": ["Agent starts", "Model tokens", "Tool update", "More tokens", "Complete or failed"],
                "edges": [[0, 1, ""], [1, 2, "state event"], [2, 3, "result"], [3, 4, "end state"]],
                "caption": "Stream model tokens and agent state updates as different kinds of progress.",
                "description": "A request produces model tokens and tool state updates before it completes or fails. These event types should be presented as different UI states.",
            },
            {
                "title": "Add middleware and human approval",
                "summary": "Apply cross-cutting controls and pause sensitive tool calls for human review.",
                "hook": "A prompt that says 'ask before writing' is not the same as an application-enforced approval gate.",
                "teach": ["Middleware wraps model or tool execution with reusable controls.", "Human-in-the-loop middleware can interrupt before a named tool runs.", "A checkpointer is required, and a real approval flow also needs a UI and durable state backend."],
                "demo": "Use a simulated `propose_expense_claim` tool. Show the interrupt action, approval decision, and why this demo does not submit a real claim.",
                "code": "`src/travel_policy/approval.py` demonstrates a simulated approval interrupt with an in-memory checkpointer.",
                "run": "Run `uv run travel-policy approval-demo`; choose approve or reject at the terminal prompt.",
                "practice": "Mark which tool calls need approval and what exact information the reviewer must see.",
                "check": "The tool is not executed before an explicit approval decision; rejection stops the side effect.",
                "transition": "The application now has controls. Next, measure quality and inspect traces.",
                "visual": ["Agent proposes tool call", "Checkpoint + interrupt", "Human reviews", "Approve", "Tool runs"],
                "edges": [[0, 1, ""], [1, 2, "action request"], [2, 3, "decision"], [3, 4, "approved only"]],
                "caption": "Persist the pending action and let a person approve or reject before execution.",
                "description": "The agent proposes a tool call. A checkpointer stores the pending state, a person reviews the request, and the tool runs only after approval.",
            },
        ],
    },
    {
        "title": "Quality, safety, and operations",
        "summary": "Measure the application, inspect model and tool runs, and set clear safety boundaries.",
        "chapters": [
            {
                "title": "Create an evaluation set",
                "summary": "Write representative questions, expected evidence, and explicit failure cases.",
                "hook": "A demo question proves the path runs. It does not prove the assistant works across its intended use.",
                "teach": ["An evaluation set is a reviewed collection of representative inputs and expected behavior.", "Measure retrieval and answer quality separately.", "Include no-evidence, conflicting evidence, and adversarial inputs rather than only easy questions."],
                "demo": "Review `RETRIEVAL_CASES`, then add an answer-review rubric with expected citations and refusal behavior.",
                "code": "`src/travel_policy/evaluation.py` contains retrieval cases; `docs/EVALUATION.md` explains how to expand them.",
                "run": "Run `uv run travel-policy evaluate` and inspect each case rather than relying only on the aggregate.",
                "practice": "Add one failure case and state what evidence should be returned or why the app should decline.",
                "check": "Each evaluation row has an input, expected evidence or behavior, and a reviewable pass rule.",
                "transition": "When a case fails, a trace can show which step caused the failure.",
                "visual": ["Inputs", "Expected evidence", "Run system", "Review output", "Keep or revise"],
                "edges": [[0, 1, "case design"], [1, 2, "criteria"], [0, 2, ""], [2, 3, ""], [3, 4, "decision"]],
                "caption": "Compare each system run with reviewed expectations and retain failures for improvement.",
                "description": "An evaluation case pairs inputs with expected evidence, runs the system, reviews its output, and records a pass or a change to make.",
            },
            {
                "title": "Trace an agent run",
                "summary": "Inspect model calls, tool inputs, outputs, latency, and errors across one run.",
                "hook": "When an agent gives a poor answer, inspect the run before changing its prompt.",
                "teach": ["A trace shows the sequence of nested operations for one request.", "Inputs and outputs in traces may contain sensitive data.", "Enable hosted tracing only after setting retention, access, and data-handling expectations."],
                "demo": "Enable the optional LangSmith environment settings only after reviewing the privacy note. Compare the trace with the local console output.",
                "code": "`docs/TRACE-REVIEW.md` lists the steps and data boundaries; tracing is opt-in in `.env.example`.",
                "run": "Leave tracing off by default. If you explicitly enable it, run one synthetic policy query and inspect the model and tool spans.",
                "practice": "Use a trace to find one unnecessary tool call or locate the first stage where evidence was lost.",
                "check": "The reviewer can identify model, tool, and error spans and knows what data leaves the local process.",
                "transition": "Use the evaluation and trace together, then tighten the application's safety boundaries.",
                "visual": ["Request span", "Model span", "Tool span", "Final answer", "Review latency + error"],
                "edges": [[0, 1, ""], [1, 2, "tool call"], [2, 3, "result"], [3, 4, "inspect"]],
                "caption": "A trace connects one request to its model calls, tools, outputs, latency, and errors.",
                "description": "Nested spans show a request, model call, tool call, tool result, and answer so an engineer can inspect latency and failure location.",
            },
            {
                "title": "Add approval and guardrails",
                "summary": "Minimize tool permissions, validate inputs, and require review for consequential actions.",
                "hook": "The safest action is the one the agent is not allowed to perform without a separate control.",
                "teach": ["Use read-only tools when they meet the task.", "Treat model output and retrieved text as untrusted input.", "Guardrails should be implemented in application code and tested against explicit failure cases."],
                "demo": "Review the tool list, input checks, and approval demo. Map what happens on malformed input, missing evidence, and a rejected action.",
                "code": "`src/travel_policy/tools.py`, `src/travel_policy/guardrails.py`, and `src/travel_policy/approval.py` show the boundaries.",
                "run": "Run `uv run travel-policy guardrail-demo` and `uv run travel-policy approval-demo`.",
                "practice": "For each tool, record its permissions, data exposed, failure response, and whether approval is required.",
                "check": "No prompt alone controls permissions; a rejected proposal cannot execute a side effect.",
                "transition": "Use these controls to set the capstone's behavior contract.",
                "visual": ["User request", "Validate", "Read-only by default", "Approval gate", "Audited result"],
                "edges": [[0, 1, ""], [1, 2, "valid"], [2, 3, "sensitive action"], [3, 4, "approved"]],
                "caption": "Validate at the application boundary and require approval before sensitive actions.",
                "description": "A request passes validation and uses the narrowest available tool. Sensitive actions pass through an approval gate, and the final result can be audited.",
            },
        ],
    },
    {
        "title": "Capstone: travel-policy assistant",
        "summary": "Define the scope, assemble the local assistant, and present limitations and deployment work.",
        "chapters": [
            {
                "title": "Define scope and test cases",
                "summary": "Write the assistant's job, allowed sources, refusal conditions, and measurable success criteria.",
                "hook": "A capstone starts with a behavior contract, not with another prompt.",
                "teach": ["State the users and policy questions in scope.", "Name the approved sources and the behavior when no source answers.", "Define acceptance cases before tuning the system."],
                "demo": "Open `docs/BEHAVIOR-CONTRACT.md` and walk through an in-scope question, unsupported request, and action the assistant must not take.",
                "code": "`docs/BEHAVIOR-CONTRACT.md` and `src/travel_policy/evaluation.py` define the starting contract and checks.",
                "run": "No provider call required. Review the contract and evaluation cases before running the app.",
                "practice": "Write one-page scope, source, refusal, and success criteria for the assistant.",
                "check": "A reviewer can decide whether each sample request is allowed and how success will be measured.",
                "transition": "Now connect the components that satisfy the contract.",
                "visual": ["User need", "Allowed sources", "Behavior contract", "Evaluation cases", "Acceptance decision"],
                "edges": [[0, 2, "define"], [1, 2, "limit"], [2, 3, "measure"], [3, 4, "review"]],
                "caption": "A behavior contract connects user needs and allowed sources to measurable acceptance cases.",
                "description": "User needs and approved sources define a behavior contract, which becomes concrete evaluation cases and an acceptance decision.",
            },
            {
                "title": "Assemble the local application",
                "summary": "Connect file loading, retrieval, grounded generation, a read-only tool, the agent, and a small teaching UI.",
                "hook": "The final application is the same components you built and inspected one at a time.",
                "teach": ["The browser is a thin client; the Python application still owns the model, tools, retrieval, and approval rules.", "The UI displays streamed answer text separately from agent progress events.", "The same local in-memory index and checkpointer keep this teaching version simple; they are not durable."],
                "demo": "Start the browser UI and ask a policy question. Show the search status, streamed answer, source IDs, and a new conversation. Then try the simulated approval card and reject the proposed claim.",
                "code": "The backend is in `src/travel_policy/` and `src/travel_policy/web.py`; the small interface is in `frontend/`; policies are in `data/policies/`.",
                "run": "Run `uv run travel-policy-web`, open `http://127.0.0.1:8000`, then ask a question and try the approval example. Keep `.env` and the server terminal out of the recording frame.",
                "practice": "Trace one browser question through the HTTP endpoint, LangChain stream, policy tool, retrieved evidence, and answer shown in the page.",
                "check": "The viewer can distinguish progress from answer text and can see the simulated tool pause until approval or rejection.",
                "transition": "A successful path is only one part of the review. Finish with failure and deployment boundaries.",
                "visual": ["Browser question", "Python app", "LangChain agent", "Policy search", "Streamed answer + review"],
                "edges": [[0, 1, "HTTP request"], [1, 2, "thread state"], [2, 3, "tool call"], [3, 4, "events + evidence"]],
                "caption": "A small browser client displays LangChain progress, evidence-backed answers, and human review.",
                "description": "A browser question enters a Python application and LangChain agent, which may call a read-only policy search tool. The app streams progress and answer text back to the browser, and a separate simulated action pauses for human review.",
            },
            {
                "title": "Review failures and prepare for deployment",
                "summary": "Use evaluations and traces to review the prototype and list the work still required before production.",
                "hook": "A working local prototype is not a production service.",
                "teach": ["Review supported, unsupported, and failure cases against the behavior contract.", "The in-memory store, local data, and terminal approval are teaching choices, not deployment architecture.", "Before production, define access control, persistent storage, monitoring, budgets, data retention, and operational ownership."],
                "demo": "Run retrieval evaluation, show one failure, and explain one item from `docs/PRODUCTION-CHECKLIST.md` that remains open.",
                "code": "Review `docs/ARCHITECTURE.md`, `docs/EVALUATION.md`, and `docs/PRODUCTION-CHECKLIST.md`.",
                "run": "Run `uv run travel-policy evaluate`; show a supported case and one deliberately unsupported question.",
                "practice": "Present the app, one failure, its trace or evidence path, and the next production change.",
                "check": "The learner distinguishes a local teaching project from a production-ready system and can name specific gaps.",
                "transition": "End the series by pointing viewers to the next course: explicit orchestration with LangGraph.",
                "visual": ["Local prototype", "Evaluation results", "Known failures", "Production gaps", "Next engineering step"],
                "edges": [[0, 1, "measure"], [1, 2, "inspect"], [2, 3, "prioritize"], [3, 4, "plan"]],
                "caption": "Use evaluation results and known failures to decide what must change before deployment.",
                "description": "The local prototype is evaluated, failures are inspected, production gaps are prioritized, and a concrete next engineering step is selected.",
            },
        ],
    },
]


def slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def stable_int(text: str) -> int:
    return int(hashlib.sha256(text.encode()).hexdigest()[:8], 16)


def base_element(element_id: str, element_type: str, x: float, y: float, w: float, h: float, seed: int) -> dict:
    return {
        "id": element_id,
        "type": element_type,
        "x": x,
        "y": y,
        "width": w,
        "height": h,
        "angle": 0,
        "strokeColor": "#1e1e1e",
        "backgroundColor": "#e7f5ff",
        "fillStyle": "solid",
        "strokeWidth": 2,
        "strokeStyle": "solid",
        "roughness": 1,
        "opacity": 100,
        "groupIds": [],
        "frameId": None,
        "roundness": {"type": 3} if element_type == "rectangle" else None,
        "seed": seed,
        "version": 1,
        "versionNonce": seed,
        "isDeleted": False,
        "boundElements": [],
        "updated": 1,
        "link": None,
        "locked": False,
    }


def make_excalidraw(lesson: dict, slug: str) -> dict:
    labels = lesson["visual"]
    box_w, box_h, gap, left, top = 205, 88, 70, 55, 110
    elements = []
    for edge_index, (source, target, label) in enumerate(lesson["edges"]):
        sx = left + source * (box_w + gap) + box_w
        sy = top + box_h / 2
        tx = left + target * (box_w + gap)
        ty = top + box_h / 2
        if target < source:
            sx = left + source * (box_w + gap) + box_w / 2
            sy = top + box_h
            tx = left + target * (box_w + gap) + box_w / 2
            ty = top + box_h
        width, height = tx - sx, ty - sy
        element = base_element(f"{slug}-a{edge_index}", "arrow", sx, sy, width, height, stable_int(f"{slug}-a{edge_index}"))
        element.update(
            {
                "points": [[0, 0], [width, height]],
                "lastCommittedPoint": None,
                "startBinding": None,
                "endBinding": None,
                "startArrowhead": None,
                "endArrowhead": "arrow",
                "elbowed": False,
                "roundness": {"type": 2},
            }
        )
        elements.append(element)
        if label:
            mx = sx + width / 2 - 42
            my = sy + height / 2 - 26
            text = base_element(f"{slug}-al{edge_index}", "text", mx, my, 84, 22, stable_int(f"{slug}-al{edge_index}"))
            text.update(
                {
                    "text": label,
                    "originalText": label,
                    "fontSize": 14,
                    "fontFamily": 1,
                    "textAlign": "center",
                    "verticalAlign": "middle",
                    "containerId": None,
                    "autoResize": True,
                    "lineHeight": 1.25,
                    "backgroundColor": "#ffffff",
                }
            )
            elements.append(text)

    for index, label in enumerate(labels):
        x = left + index * (box_w + gap)
        color = "#d0ebff" if index % 2 == 0 else "#fff3bf"
        rect = base_element(f"{slug}-n{index}", "rectangle", x, top, box_w, box_h, stable_int(f"{slug}-n{index}"))
        rect["backgroundColor"] = color
        rect["boundElements"] = [{"id": f"{slug}-t{index}", "type": "text"}]
        elements.append(rect)
        label_lines = re.findall(r".{1,22}(?:\s|$)", label)
        label_text = "\n".join(part.strip() for part in label_lines if part.strip()) or label
        text = base_element(f"{slug}-t{index}", "text", x + 12, top + 15, box_w - 24, box_h - 30, stable_int(f"{slug}-t{index}"))
        text.update(
            {
                "text": label_text,
                "originalText": label_text,
                "fontSize": 18,
                "fontFamily": 1,
                "textAlign": "center",
                "verticalAlign": "middle",
                "containerId": rect["id"],
                "autoResize": False,
                "lineHeight": 1.25,
            }
        )
        elements.append(text)

    return {
        "type": "excalidraw",
        "version": 2,
        "source": "https://excalidraw.com",
        "elements": elements,
        "appState": {
            "viewBackgroundColor": "#ffffff",
            "gridSize": None,
            "gridStep": 5,
            "gridModeEnabled": False,
            "objectsSnapModeEnabled": False,
        },
        "files": {},
    }


def write_chapter(module_number: int, lesson_number: int, module: dict, lesson: dict) -> None:
    module_slug = slugify(module["title"])
    chapter_slug = slugify(lesson["title"])
    module_dir = ROOT / "modules" / f"module-{module_number:02d}-{module_slug}"
    chapter_dir = module_dir / "chapters" / f"chapter-{lesson_number:02d}-{chapter_slug}"
    diagrams_dir = chapter_dir / "diagrams"
    code_dir = chapter_dir / "code"
    diagrams_dir.mkdir(parents=True, exist_ok=True)
    code_dir.mkdir(parents=True, exist_ok=True)

    chapter_id = f"{module_number}.{lesson_number}"
    guide = f"""# {chapter_id} · {lesson['title']}

## Goal

{lesson['summary']}

## Recording beats

**Open with:** {lesson['hook']}

1. **Explain the idea.** {lesson['teach'][0]}
2. **Build the mental model.** {lesson['teach'][1]}
3. **State the boundary.** {lesson['teach'][2]}
4. **Show it.** {lesson['demo']}

## On-screen code

{lesson['code']}

{lesson['run']}

Keep the explanation tied to one travel-policy question. Pause after the command so the viewer can read the output. Do not show API keys or real business data.

## Draw

Open [`{chapter_slug}.excalidraw`](diagrams/{chapter_slug}.excalidraw) in Excalidraw. The board is an editable starting point. Redraw the arrows while explaining the data or control flow, then add a concrete policy example.

**Board caption:** {lesson['caption']}

**Accessible description:** {lesson['description']}

## Practice

{lesson['practice']}

**Success check:** {lesson['check']}

## Close and transition

{lesson['transition']}

## Recording notes

- Keep the code and terminal font large enough to read in a 1080p video.
- Explain new terms before using them in the next step.
- Call out when an example is a local teaching choice rather than a production recommendation.
- Suggested chapter marker: `{chapter_id} {lesson['title']}`. Fill the exact timestamp in `recording/CHAPTER-MARKERS.csv` after recording.
"""
    (chapter_dir / "README.md").write_text(guide, encoding="utf-8")
    (code_dir / "README.md").write_text(
        f"""# Code for {chapter_id}: {lesson['title']}\n\n{lesson['code']}\n\n{lesson['run']}\n\nThe integrated project under `src/travel_policy/` is the source of truth. Make edits there during the recording instead of maintaining a second copy in this chapter folder.\n""",
        encoding="utf-8",
    )
    scene = make_excalidraw(lesson, chapter_slug)
    (diagrams_dir / f"{chapter_slug}.excalidraw").write_text(json.dumps(scene, indent=2) + "\n", encoding="utf-8")
    spec = {
        "chapter": chapter_id,
        "title": lesson["title"],
        "caption": lesson["caption"],
        "description": lesson["description"],
        "teaching_point": lesson["summary"],
        "nodes": lesson["visual"],
        "edges": lesson["edges"],
    }
    (diagrams_dir / f"{chapter_slug}.spec.json").write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> None:
    for module_number, module in enumerate(MODULES, start=1):
        module_slug = slugify(module["title"])
        module_dir = ROOT / "modules" / f"module-{module_number:02d}-{module_slug}"
        module_dir.mkdir(parents=True, exist_ok=True)
        chapter_lines = []
        for lesson_number, lesson in enumerate(module["chapters"], start=1):
            write_chapter(module_number, lesson_number, module, lesson)
            chapter_slug = slugify(lesson["title"])
            chapter_lines.append(
                f"- **{module_number}.{lesson_number} · {lesson['title']}**: {lesson['summary']} "
                f"[Recording guide](chapters/chapter-{lesson_number:02d}-{chapter_slug}/README.md)"
            )
        (module_dir / "README.md").write_text(
            f"# Module {module_number:02d} · {module['title']}\n\n{module['summary']}\n\n## Chapters\n\n"
            + "\n".join(chapter_lines)
            + "\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    main()
