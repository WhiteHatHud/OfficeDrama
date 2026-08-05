"""
Image Agent
------------
Calls Nano Banana Pro (Gemini's `gemini-3-pro-image-preview` model) with the
image_prompt produced by the Copywriter Agent, and returns image bytes
(PNG/JPG) to hand back to the frontend. No file is saved server-side —
the response streams straight back to the client (stateless, per PRD §3).

TODO (in Antigravity, with your GCP project + auth wired up):
- Confirm the exact model ID is still `gemini-3-pro-image-preview` at build
  time (image model IDs move fast — check ai.google.dev/gemini-api/docs
  /image-generation before wiring this up for real)
- Decide Vertex AI vs Google AI Studio auth path for your business project
  (Vertex AI is the production-grade path for a GCP business project)
- Wire this as an ADK "tool" the orchestrator calls, or as a plain function
  call at the end of the Workflow — either works, tool-call keeps it
  consistent with the rest of the agent pipeline
"""

import os

# TODO: pick ONE of these auth paths depending on how your GCP project is set up.
#
# --- Option A: Google AI Studio (simplest, good for local dev) ---
# from google import genai
# client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
#
# --- Option B: Vertex AI (recommended for a GCP business project) ---
# from google import genai
# client = genai.Client(
#     vertexai=True,
#     project=os.environ["GCP_PROJECT_ID"],
#     location=os.environ.get("GCP_LOCATION", "us-central1"),
# )

IMAGE_MODEL = "gemini-3-pro-image-preview"  # Nano Banana Pro — best text rendering


def generate_sign_image(image_prompt: str) -> bytes:
    """
    Calls the image model and returns raw image bytes (PNG).

    TODO: implement using the client from Option A or B above, e.g.:

        response = client.models.generate_images(
            model=IMAGE_MODEL,
            prompt=image_prompt,
        )
        return response.images[0].image_bytes
    """
    raise NotImplementedError(
        "Wire up generate_sign_image() in Antigravity once GCP auth is configured."
    )
