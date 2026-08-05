"""
FastAPI entrypoint for the Passive-Aggressive Sign Maker.

Stateless by design (PRD §3): every request carries the full state it needs
(the questionnaire answers so far). Nothing is stored server-side.

Local dev:
    uvicorn main:app --reload

Cloud Run:
    Built via infra/Dockerfile, deployed with `gcloud run deploy`.

TODO (in Antigravity, once agents are wired up):
- Hook /api/questionnaire and /api/generate to the real orchestrator
- Add CORS config once you know the frontend's deployed origin
- Add basic rate limiting before this goes anywhere public (PRD §9)
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os

from agents.interviewer_agent import load_questionnaire
from agents.orchestrator import run_pipeline

app = FastAPI(title="Passive-Aggressive Sign Maker")


class Answers(BaseModel):
    grievance: str
    location: str
    spice_level: str
    detail: str | None = None


@app.get("/api/questionnaire")
def get_questionnaire():
    """Returns the fixed question set for the frontend to render."""
    return load_questionnaire()


@app.post("/api/generate")
def generate_sign(answers: Answers):
    """
    Takes completed questionnaire answers, runs the agent pipeline,
    and returns the generated sign image. Stateless: this request
    carries everything needed, nothing is saved after responding.

    TODO: wire this to actually return image bytes/base64 once
    run_pipeline() is implemented.
    """
    try:
        image_bytes = run_pipeline(answers.model_dump())
        # TODO: return as base64 JSON or a StreamingResponse of image/png
        raise NotImplementedError
    except NotImplementedError:
        raise HTTPException(
            status_code=501,
            detail="Pipeline not wired up yet — finish agents/* in Antigravity.",
        )


# Serve the static frontend from the same Cloud Run service (simple default,
# see PRD §4 — split to Firebase Hosting instead if you'd rather).
frontend_dir = os.path.join(os.path.dirname(__file__), "..", "frontend")
if os.path.isdir(frontend_dir):
    app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")
