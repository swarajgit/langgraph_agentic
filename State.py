from typing import TypedDict, List, Any

class State(TypedDict):
    question: str
    facts: List[str]
    conflict: bool
    choosen_fact: Any
    trace: List[dict]
    answer: str