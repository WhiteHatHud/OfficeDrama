"""
Copywriter Agent
-----------------
Takes the questionnaire answers and turns them into:
  1. `sign_copy`   — the actual short headline + body text for the sign
  2. `image_prompt` — a structured prompt for the Image Agent describing
                       layout, style, color palette, and where the text sits

This is the agent that enforces the tone guardrail (see PRD §7):
polite, funny, sarcastic-but-office-safe. No profanity. No named individuals
(generalize anything that looks like a real name in the "detail" field).

TODO (in Antigravity):
- Wire up as a google.adk.Agent using a text model (e.g. gemini-3-1-flash or
  gemini-3-pro depending on quality/cost tradeoff you want for copy)
- Test the guardrail instructions actually hold under a few adversarial inputs
  (e.g. someone typing a real coworker's name into "detail")
"""

from google.adk import Agent

SYSTEM_PROMPT = """\
You write short, funny, POLITE office signs. You are given a grievance,
a location, a spice level (Mildly Miffed / Pointedly Polite / Maximum Shade),
and an optional detail.

Rules (never break these):
- Never use profanity.
- Never target or name a real individual. If the "detail" field contains
  what looks like a real person's name, replace it with something general
  like "a certain someone" or "whoever keeps doing this".
- Keep it office-appropriate even at "Maximum Shade" — think witty HR-approved
  shade, not a genuine complaint or harassment.
- Keep the headline under 8 words. Keep the body under 25 words.

Output JSON with exactly these fields:
{
  "headline": "...",
  "body": "...",
  "image_prompt": "a detailed prompt describing the sign's visual style, \
layout, color palette, iconography, and exactly what text should appear \
where — written for an image generation model"
}
"""

# TODO: replace with a real ADK Agent definition once tested in Antigravity.
# Sketch:
#
# copywriter_agent = Agent(
#     name="copywriter",
#     model="gemini-3-1-flash",
#     instructions=SYSTEM_PROMPT,
# )

copywriter_agent = None  # TODO: assign the real Agent() above
