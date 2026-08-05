# 🪧 Passive-Aggressive Sign Maker

A chat-style questionnaire that turns your office grievance into a
politely sarcastic, beautifully designed printable sign — generated with
Google's Nano Banana Pro image model, orchestrated with Google ADK.

**Read `PRD.md` first.** It has the full product spec, decisions, and open
questions. `docs/architecture.md` has the technical quick-reference.

## Status

This repo is a **scaffold**, built by Claude Code, meant to be opened and
finished in **Antigravity CLI** against your GCP business project. Every
file with a `# TODO` comment needs real credentials/testing to complete.

## Quick start (once wired up)

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

Then open `http://localhost:8000`.

## Repo layout

- `backend/` — FastAPI app + ADK agents (Interviewer, Copywriter, Image)
- `frontend/` — static chat UI (HTML/CSS/JS)
- `infra/` — Dockerfile + Cloud Build config for Cloud Run
- `docs/` — architecture notes
- `PRD.md` — full product spec

## Next steps in Antigravity

1. Set up `.env` from `.env.example` (GCP project id, region, auth mode)
2. Finish the three agent stubs in `backend/agents/`
3. Wire `image_agent.py` to a real Gemini client (AI Studio key or Vertex AI)
4. Test locally, then deploy via `infra/cloudbuild.yaml`
