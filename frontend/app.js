/**
 * Passive-Aggressive Sign Maker — frontend chat logic.
 *
 * Fully stateless per PRD §3: all answers live only in this tab's memory
 * (the `answers` object below). Nothing is persisted, nothing survives
 * a refresh. That's intentional.
 *
 * TODO (in Antigravity):
 * - Point API calls at your deployed Cloud Run URL (or same-origin if
 *   frontend is served by the same FastAPI app, which is the v1 default).
 * - Confirm /api/generate's response shape once backend/main.py is wired
 *   up (currently returns 501 Not Implemented — see main.py TODOs).
 */

const chatEl = document.getElementById("chat");
const formEl = document.getElementById("answer-form");
const inputEl = document.getElementById("answer-input");
const resultEl = document.getElementById("result");
const signImageEl = document.getElementById("sign-image");
const downloadLinkEl = document.getElementById("download-link");
const regenerateBtn = document.getElementById("regenerate");

let questions = [];
let currentIndex = 0;
const answers = {};

function addBubble(text, who) {
  const div = document.createElement("div");
  div.className = `bubble ${who}`;
  div.textContent = text;
  chatEl.appendChild(div);
  chatEl.scrollTop = chatEl.scrollHeight;
}

async function loadQuestionnaire() {
  const res = await fetch("/api/questionnaire");
  const data = await res.json();
  questions = data.questions;
  askCurrentQuestion();
}

function askCurrentQuestion() {
  if (currentIndex >= questions.length) {
    submitAnswers();
    return;
  }
  const q = questions[currentIndex];
  let prompt = q.prompt;
  if (q.type === "single_select") {
    prompt += ` (${q.options.join(" / ")})`;
  }
  addBubble(prompt, "bot");
}

formEl.addEventListener("submit", (e) => {
  e.preventDefault();
  const value = inputEl.value.trim();
  const q = questions[currentIndex];

  if (q.required && !value) {
    addBubble("Just need a quick answer for this one!", "bot");
    return;
  }

  if (value) addBubble(value, "user");
  answers[q.id] = value;
  inputEl.value = "";
  currentIndex += 1;
  askCurrentQuestion();
});

async function submitAnswers() {
  addBubble("Whipping up your sign...", "bot");
  try {
    const res = await fetch("/api/generate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(answers),
    });
    if (!res.ok) throw new Error(await res.text());

    // TODO: adjust once backend returns real image data
    // (e.g. base64 PNG in JSON, or a StreamingResponse blob).
    const blob = await res.blob();
    const url = URL.createObjectURL(blob);
    signImageEl.src = url;
    downloadLinkEl.href = url;
    resultEl.classList.remove("hidden");
  } catch (err) {
    addBubble(
      "The sign generator isn't wired up yet — finish backend/agents in Antigravity.",
      "bot"
    );
  }
}

regenerateBtn.addEventListener("click", () => {
  resultEl.classList.add("hidden");
  currentIndex = 0;
  for (const key in answers) delete answers[key];
  askCurrentQuestion();
});

loadQuestionnaire();
