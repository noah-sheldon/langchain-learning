const form = document.querySelector("#chat-form");
const questionInput = document.querySelector("#question");
const messages = document.querySelector("#messages");
const sendButton = document.querySelector("#send-button");
const errorBanner = document.querySelector("#error-banner");
const threadLabel = document.querySelector("#thread-label");
const runSteps = [...document.querySelectorAll("#run-steps li")];
const approvalCard = document.querySelector("#approval-card");
const approvalDetails = document.querySelector("#approval-details");
const approvalStatus = document.querySelector("#approval-status");
const approvalButton = document.querySelector("#start-approval");
const decisionButtons = [document.querySelector("#approve-action"), document.querySelector("#reject-action")];

let threadId = sessionStorage.getItem("travel-policy-thread") || crypto.randomUUID();
let pendingApproval = false;
sessionStorage.setItem("travel-policy-thread", threadId);
threadLabel.textContent = `Thread ${threadId.slice(0, 8)}`;

function addMessage(kind, label, text = "") {
  const article = document.createElement("article");
  article.className = `message ${kind}-message`;
  const heading = document.createElement("span");
  heading.className = "message-label";
  heading.textContent = label;
  const paragraph = document.createElement("p");
  paragraph.textContent = text;
  article.append(heading, paragraph);
  messages.append(article);
  messages.scrollTop = messages.scrollHeight;
  return paragraph;
}

function addStatus(text) {
  const item = document.createElement("p");
  item.className = "status-message";
  item.textContent = `↳ ${text}`;
  messages.append(item);
  messages.scrollTop = messages.scrollHeight;
}

function setStep(name) {
  const position = { question: 0, search: 1, answer: 2 }[name];
  runSteps.forEach((step, index) => {
    step.classList.toggle("is-active", index === position);
    step.classList.toggle("is-done", index < position);
  });
}

async function readEventStream(response, onEvent) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";
  while (true) {
    const { value, done } = await reader.read();
    buffer += decoder.decode(value || new Uint8Array(), { stream: !done });
    const records = buffer.split("\n\n");
    buffer = records.pop() || "";
    for (const record of records) {
      const type = record.match(/^event: (.+)$/m)?.[1];
      const data = record.match(/^data: (.+)$/m)?.[1];
      if (type && data) onEvent(type, JSON.parse(data));
    }
    if (done) break;
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const question = questionInput.value.trim();
  if (!question) return;
  errorBanner.hidden = true;
  addMessage("user", "You", question);
  const answer = addMessage("assistant", "Assistant");
  questionInput.value = "";
  sendButton.disabled = true;
  setStep("question");

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question, thread_id: threadId }),
    });
    if (!response.ok) {
      const body = await response.json();
      throw new Error(body.detail || "The request was rejected.");
    }
    await readEventStream(response, (type, data) => {
      if (type === "status") {
        setStep("search");
        addStatus(data.text);
      } else if (type === "token") {
        setStep("answer");
        answer.textContent += data.text;
        messages.scrollTop = messages.scrollHeight;
      } else if (type === "error") {
        errorBanner.textContent = data.text;
        errorBanner.hidden = false;
      } else if (type === "complete") {
        setStep("answer");
      }
    });
  } catch (error) {
    errorBanner.textContent = error.message;
    errorBanner.hidden = false;
  } finally {
    sendButton.disabled = false;
    questionInput.focus();
  }
});

document.querySelector("#new-thread").addEventListener("click", () => {
  threadId = crypto.randomUUID();
  sessionStorage.setItem("travel-policy-thread", threadId);
  threadLabel.textContent = `Thread ${threadId.slice(0, 8)}`;
  messages.replaceChildren();
  addMessage("assistant", "Assistant", "New conversation. Ask about the sample travel policies.");
  setStep("question");
  errorBanner.hidden = true;
});

approvalButton.addEventListener("click", async () => {
  approvalButton.disabled = true;
  approvalCard.hidden = false;
  approvalStatus.textContent = "Asking the agent to prepare a simulated claim…";
  approvalDetails.textContent = "";
  try {
    const response = await fetch("/api/approval/start", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ thread_id: crypto.randomUUID() }),
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.detail || "Could not start approval.");
    if (result.status === "approval_required") {
      pendingApproval = true;
      approvalStatus.textContent = "Review the proposed tool call. It is paused.";
      approvalDetails.textContent = `${result.tool}\n${JSON.stringify(result.arguments, null, 2)}`;
      decisionButtons.forEach((button) => { button.disabled = false; });
      approvalCard.dataset.threadId = result.thread_id;
    } else {
      approvalStatus.textContent = "The agent completed without requesting a tool call.";
      approvalDetails.textContent = result.text;
    }
  } catch (error) {
    approvalStatus.textContent = error.message;
  } finally {
    approvalButton.disabled = false;
  }
});

decisionButtons.forEach((button) => button.addEventListener("click", async () => {
  if (!pendingApproval) return;
  decisionButtons.forEach((item) => { item.disabled = true; });
  const decision = button.id === "approve-action" ? "approve" : "reject";
  approvalStatus.textContent = decision === "approve" ? "Resuming after approval…" : "Resuming after rejection…";
  try {
    const response = await fetch("/api/approval/decision", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ thread_id: approvalCard.dataset.threadId, decision }),
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.detail || "Could not resume approval.");
    approvalStatus.textContent = decision === "approve" ? "Approved. The simulated tool ran." : "Rejected. The simulated tool did not run.";
    approvalDetails.textContent = result.text;
    pendingApproval = false;
  } catch (error) {
    approvalStatus.textContent = error.message;
    decisionButtons.forEach((item) => { item.disabled = false; });
  }
}));
