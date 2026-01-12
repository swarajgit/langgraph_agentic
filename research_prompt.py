RESEARCH_PROMPT = """
You are a research agent.

Given the question:
"{}"

Return 2-4 factual, neutral, concise statements that are relevant.
Do NOT answer the question.
Do NOT add opinions or recommendations.

Return ONLY valid JSON in this format:
{
  "facts": [
    "fact 1",
    "fact 2"
  ]
}
"""
