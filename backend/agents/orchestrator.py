"""
Orchestrator
-------------
Wires Interviewer -> Copywriter -> Image agents into a single sequential
ADK Workflow. This is the entrypoint main.py calls per chat turn.

TODO (in Antigravity):
- Replace the placeholder pipeline() function below with a real
  google.adk Workflow once the three agents above are implemented and
  tested individually.
- Sequential flow only for v1: no branching needed since the questionnaire
  is fixed (see PRD §5).
"""

from .interviewer_agent import interviewer_agent, load_questionnaire
from .copywriter_agent import copywriter_agent
from .image_agent import generate_sign_image

# TODO: once agents are real, wire with google.adk.Workflow, e.g.:
#
# from google.adk import Workflow
#
# sign_pipeline = Workflow(
#     name="passive_aggressive_sign_pipeline",
#     steps=[interviewer_agent, copywriter_agent],
# )


def run_pipeline(answers: dict) -> bytes:
    """
    Stateless entrypoint: given a completed questionnaire `answers` dict,
    runs Copywriter -> Image and returns final image bytes.

    (Interviewer's job happens turn-by-turn on the frontend/chat layer,
    not here — by the time this is called, the questionnaire is complete.)
    """
    # TODO: replace with real copywriter_agent.run(answers) call
    # copy_result = copywriter_agent.run(answers)
    # image_bytes = generate_sign_image(copy_result["image_prompt"])
    # return image_bytes
    raise NotImplementedError(
        "Wire up run_pipeline() once agents are implemented in Antigravity."
    )
