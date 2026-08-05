"""
Interviewer Agent
------------------
Walks the user through the fixed questionnaire (backend/data/questionnaire.json)
one question at a time. Intentionally NOT a freeform chatbot — it just asks,
lightly validates, and moves on. Keeps behavior predictable and cheap.

TODO (in Antigravity, with your GCP project wired up):
- Wire this up as a google.adk.Agent
- Load questionnaire.json and expose it as agent instructions / a tool
- Validate required fields aren't empty before advancing
- Emit a structured `answers` dict when the questionnaire is complete, e.g.:
    {
      "grievance": "...",
      "location": "Kitchen",
      "spice_level": "Maximum Shade",
      "detail": "..."
    }
"""

from google.adk import Agent
import json
import os

QUESTIONNAIRE_PATH = os.path.join(
    os.path.dirname(__file__), "..", "data", "questionnaire.json"
)


def load_questionnaire() -> dict:
    with open(QUESTIONNAIRE_PATH, "r") as f:
        return json.load(f)


# TODO: replace with a real ADK Agent definition once tested in Antigravity.
# Sketch:
#
# interviewer_agent = Agent(
#     name="interviewer",
#     model="gemini-3-1-flash",  # cheap/fast model is fine for this step
#     instructions=(
#         "You ask the user the questions in questionnaire.json, in order, "
#         "one at a time. Do not ask anything else. Do not answer for the user. "
#         "If a required answer is empty, politely re-ask. Once all questions "
#         "are answered, output the collected answers as JSON and nothing else."
#     ),
# )

interviewer_agent = None  # TODO: assign the real Agent() above
