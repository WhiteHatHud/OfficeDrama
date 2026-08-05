# PRD — Passive-Aggressive Sign Maker

**Status:** Draft v1
**Owner:** You
**Build environment:** Antigravity CLI, Google ADK, Gemini API (Nano Banana Pro)
**Author of this doc:** Claude, at your request

---

## 1. Objective

A small web app that turns an office grievance into a beautifully designed, funny, *politely sarcastic* printable sign — the kind you'd tape above the sink that says something like "Your mother doesn't work here, please wash your mug 🫖" but rendered as an actual designed graphic, not plain text.

The user answers a short, guided questionnaire (chat-style). Their answers are turned into a design brief by an AI agent, which is then sent to a Gemini image-generation model to produce the final sign as a downloadable image.

**Tone contract:** Polite. Funny. Sarcastic in a "office HR would still approve this" way — never genuinely hostile, never targeting a named individual, never profane. This is a hard content guardrail, not just a style note (see §7).

---

## 2. Core User Flow

1. User opens the web app and starts a **chat-style questionnaire**.
2. The **Interviewer Agent** asks a small, fixed sequence of questions (see §5) — grievance topic, severity/tone dial, office location the sign will live in, and any optional detail.
3. Once all questions are answered, the **Copywriter Agent** turns the raw answers into:
   - a short sign headline + body copy (the actual words on the sign)
   - a structured **image generation prompt** (style, layout, mood, color palette, where text sits)
4. The **Image Agent** calls **Nano Banana Pro** (`gemini-3-pro-image-preview`) with that prompt to generate the sign as an image, with the copy text baked directly into the image (this model tier is chosen specifically because it renders legible text reliably — see §6).
5. The image streams back to the user in the chat UI with a **Download PNG/JPG** button and a **"Regenerate" / "Try another vibe"** option.
6. Nothing is persisted server-side — the session is stateless (see §4 and your confirmed answer). If the user refreshes, the session is gone.

---

## 3. Confirmed Decisions (from you)

| Decision | Answer |
|---|---|
| Output format | Downloadable image only (PNG/JPG) — no PDF |
| Database | **None.** Fully stateless — nothing saved server-side |
| Repo destination | Local git repo only, you'll push it yourself later |
| Cloud project | You already have a Google Cloud **business project** — we'll assume Vertex AI / Gemini API is enabled on it |
| Agent framework | Google ADK, dominant |
| Build tool | Antigravity CLI |

**Note on "no database":** I still recommend keeping this door open. Even fully stateless, you'll likely want *client-side* state (React/JS state in the browser tab) to hold the questionnaire answers while the user is mid-flow — that's not a database, just in-memory app state, and it's already in scope. If you later want a "hall of fame" of past signs or shareable links, **Firestore** would be the natural fit (serverless, pay-per-use, integrates natively with Cloud Run + ADK). Flagging this as a future option, not building it now.

---

## 4. Architecture

```
┌─────────────────┐      HTTPS       ┌──────────────────────────┐
│  Frontend (web)  │ ───────────────▶ │   Backend (Cloud Run)     │
│  Chat-style UI   │ ◀─────────────── │   FastAPI + Google ADK    │
└─────────────────┘   image bytes /   │                            │
                        JSON           │  ┌──────────────────────┐ │
                                       │  │ Orchestrator (ADK)    │ │
                                       │  │  ├─ Interviewer Agent │ │
                                       │  │  ├─ Copywriter Agent  │ │
                                       │  │  └─ Image Agent  ─────┼─┼──▶ Gemini API
                                       │  │      (calls Nano      │ │    (Nano Banana Pro)
                                       │  │       Banana Pro)     │ │
                                       │  └──────────────────────┘ │
                                       └──────────────────────────┘
```

- **No database.** Session state lives only in the browser tab (JS state) and is passed back to the backend on each turn as part of the request payload — the backend itself holds nothing between requests.
- **Backend:** Python, FastAPI, deployed on **Cloud Run** (serverless, scales to zero — cheap for a low-traffic fun app, fits a business GCP project cleanly).
- **Agent framework:** Google ADK orchestrates the 3 agents above as a `Workflow` (sequential: Interviewer → Copywriter → Image).
- **Image model:** Gemini API, model `gemini-3-pro-image-preview` (Nano Banana Pro).
- **Frontend:** Simple static chat UI (HTML/CSS/JS to start — can upgrade to React later). Hosted on **Cloud Run** alongside the backend, or **Firebase Hosting** if you prefer a CDN-served static frontend talking to the Cloud Run API. *(Flagging: I defaulted to serving frontend as static files from the same Cloud Run service for simplicity — say the word if you'd rather split it to Firebase Hosting.)*

---

## 5. Questionnaire Design

Kept short on purpose — 4 questions, single chat thread, no branching logic needed for v1:

1. **What's the grievance?** (free text) — e.g. "people keep taking my labeled lunch"
2. **Where does this sign live?** (single select) — Kitchen / Fridge / Office door / Meeting room / Bathroom / Shared desk / Other
3. **How spicy should it be?** (slider or 3-way select) — Mildly Miffed → Pointedly Polite → Maximum Shade (still SG-office-appropriate, never crosses into hostile — enforced by the Copywriter Agent's system prompt, not just UI copy)
4. **Optional detail** (free text, skippable) — anything specific to reference (no names of real people — enforced, see §7)

The Interviewer Agent's job is just to ask these in order and lightly validate (e.g., re-ask if grievance is empty). It is intentionally *not* a freeform chatbot — keeps cost and unpredictability low.

`backend/data/questionnaire.json` in this repo holds the question definitions so copy can be edited without touching agent code.

---

## 6. Model & Tool Choices

| Need | Choice | Why |
|---|---|---|
| Agent orchestration | **Google ADK** (Python) | You asked for it dominantly; it's Google's own open-source multi-agent framework, first-class Gemini support, `Workflow` API fits a linear 3-step pipeline well |
| Image generation | **Nano Banana Pro** — `gemini-3-pro-image-preview` | Signs are mostly *text*. Nano Banana Pro is the tier that reliably renders legible in-image text (headline + body copy baked into the graphic); Nano Banana 2/Lite are faster/cheaper but noticeably worse at text rendering, which would defeat the point of a "sign" |
| Hosting | **Cloud Run** | Serverless, scales to zero, fits an existing GCP business project, simple `gcloud run deploy` from the repo |
| CLI/build tool | **Antigravity CLI** | Your choice — terminal-first agent surface, current replacement for Gemini CLI, works directly against your GCP project |

**Cost note:** Nano Banana Pro runs ~$0.13/image (2K) at time of writing. For a low-traffic internal/fun tool this is trivial, but worth knowing if this ever gets shared widely — happy to add a rate limit if so.

---

## 7. Guardrails (product + content)

- **Tone guardrail:** The Copywriter Agent's system prompt explicitly instructs: polite phrasing, humor over hostility, no profanity, no targeting named individuals, nothing that reads as harassment or a genuine HR complaint. This is enforced in the prompt, and Gemini's own safety filters act as a second layer.
- **No real people named or depicted.** If the "optional detail" field contains what looks like a real name, the Copywriter Agent should generalize it (e.g., "a certain someone") rather than pass it through verbatim.
- **No database = no retained grievance data.** Given the topic (workplace friction), statelessness is actually a nice privacy property here, not just a technical choice.
- **Content this app will not attempt:** real HR complaint drafting, anything doxxing/identifying, anything that could read as workplace harassment if printed and posted.

---

## 8. Repo Structure (what Claude Code is about to scaffold)

```
passive-aggressive-sign-maker/
├── PRD.md                     ← this file
├── README.md
├── .gitignore
├── .env.example
├── backend/
│   ├── requirements.txt
│   ├── main.py                ← FastAPI entrypoint, Cloud Run ready
│   ├── agents/
│   │   ├── orchestrator.py    ← ADK Workflow wiring the 3 agents
│   │   ├── interviewer_agent.py
│   │   ├── copywriter_agent.py
│   │   └── image_agent.py     ← calls Nano Banana Pro
│   └── data/
│       └── questionnaire.json
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
├── infra/
│   ├── Dockerfile
│   └── cloudbuild.yaml
└── docs/
    └── architecture.md
```

This scaffold is **stubbed, not fully wired** — I don't have your GCP credentials or a live ADK/Gemini environment in this sandbox to test against. Every stub is marked `# TODO` where it needs your project ID, auth, and testing inside Antigravity. This is meant to be the clean starting point you open in Antigravity CLI and finish wiring up there.

---

## 9. Open Questions / Things to Reconfirm Before Building Further

- Do you want **Google Sign-In** at all, or should this stay fully anonymous (no login, no user accounts)? Currently assumed: **no login**, since there's no database to attach an account to.
- Should the frontend be plain HTML/JS (fast to scaffold, easy for ADK/Antigravity to iterate on) or do you want React from the start?
- Any brand/visual direction for the sign itself (e.g. "looks like a printed office memo" vs "looks like a cute illustrated poster")? Currently left open in the Copywriter Agent's prompt — it picks a style per spice level.
- Rate limiting / abuse prevention if this ever gets a public URL — worth a follow-up once you're ready to deploy, not needed for local dev.

---

## 10. Non-Goals (v1)

- No PDF export (per your answer)
- No saved history / no accounts / no database
- No multi-language support
- No editing the generated image after the fact (regenerate only)
