from State import State
import json
from groq import Groq
import os
from typing import Dict

API_KEY = os.environ.get('GROQ_API_KEY')
client = Groq(api_key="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")

def research_agent(state: State) -> Dict:
    """Research agent that finds relevant facts for a question."""
    print("Research Agent received state:", state)
    print("Generating research facts for question:", state["question"])
    
    RESEARCH_PROMPT = (
        "You are a research agent. Given the question: \"{question}\" "
        "Return only TWO factual, neutral, concise statements that are relevant. "
        "Do NOT answer the question. "
        "Do NOT add opinions or recommendations. "
        "Return ONLY valid JSON in this format:\n"
        "{{\n"
        "  \"facts\": [\n"
        "    \"fact 1\",\n"
        "    \"fact 2\"\n"
        "  ]\n"
        "}}"
    )

    prompt = RESEARCH_PROMPT.format(question=state["question"])
    print("Research Agent prompt:", prompt)

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": "You are a research agent that finds relevant facts."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.0,
    )

    facts = json.loads(response.choices[0].message.content)['facts']
    print("Research Agent retrieved facts:", facts)

    trace = [{"agent": "research_agent", "output": f} for f in facts]

    return {
        "facts": facts,
        "trace": trace
    }

def main():
    print("Running research_agent main()")
    initial_state: State = {
        "question": "Is fine-tuning always better than RAG for LLMs?",
        "facts": [],
        "conflict": False,
        "choosen_fact": None,
        "trace": [],
        "answer": ""
    }

    updated_state = research_agent(initial_state)
    print("Updated state:", updated_state)

if __name__ == "__main__":
    main()