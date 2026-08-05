# Architecture Notes

See `PRD.md` for the full product spec. This file is just the technical
quick-reference for whoever (you, in Antigravity) picks this up next.

## Pipeline

```
User answers (frontend, in-memory) 
  -> POST /api/generate 
  -> backend/agents/orchestrator.run_pipeline() 
      -> Copywriter Agent (text model) -> {headline, body, image_prompt}
      -> Image Agent -> Nano Banana Pro (gemini-3-pro-image-preview) -> image bytes
  -> response streamed back to frontend, nothing saved
```

The Interviewer Agent's questions live client-side (frontend/app.js walks
`backend/data/questionnaire.json`); the backend only gets involved once all
answers are collected, keeping the API surface tiny and stateless.

## Auth note

Two Gemini auth paths are sketched in `backend/agents/image_agent.py`:
- Google AI Studio API key (fastest for local dev)
- Vertex AI with your GCP business project (recommended once you're ready
  to deploy — ties usage/billing to the same project as Cloud Run)

## What's NOT built yet

Everything marked `# TODO` in `backend/agents/*.py` — this repo is a
scaffold, not a working app yet. The actual ADK `Agent`/`Workflow` wiring
and the live Gemini image call need to happen inside Antigravity where you
have real GCP credentials to test against.
